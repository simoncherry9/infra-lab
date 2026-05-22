#!/usr/bin/env bash
# Simple WireGuard automatic setup for a VPS (Ubuntu/Debian)
# Usage: sudo ./wireguard_setup.sh <SERVER_PUBLIC_IP> <CLIENT_NAME>

set -e

if [[ $EUID -ne 0 ]]; then
   echo "Este script debe ejecutarse como root" >&2
   exit 1
fi

SERVER_IP="$1"
CLIENT_NAME="${2:-client}"

# Install wireguard
apt-get update -y && apt-get install -y wireguard qrencode

# Generate server keys
umask 077
wg genkey | tee /etc/wireguard/server_privatekey | wg pubkey > /etc/wireguard/server_publickey

# Server config
cat > /etc/wireguard/wg0.conf <<EOF
[Interface]
Address = 10.0.0.1/24
ListenPort = 51820
PrivateKey = $(cat /etc/wireguard/server_privatekey)
PostUp = iptables -A FORWARD -i wg0 -j ACCEPT; iptables -t nat -A POSTROUTING -o eth0 -j MASQUERADE
PostDown = iptables -D FORWARD -i wg0 -j ACCEPT; iptables -t nat -D POSTROUTING -o eth0 -j MASQUERADE
EOF

# Enable IP forwarding
sysctl -w net.ipv4.ip_forward=1
sed -i '/^#*net.ipv4.ip_forward/s/^#*//' /etc/sysctl.conf

# Generate client keys
wg genkey | tee /etc/wireguard/${CLIENT_NAME}_privatekey | wg pubkey > /etc/wireguard/${CLIENT_NAME}_publickey

# Client config
cat > /etc/wireguard/${CLIENT_NAME}.conf <<EOF
[Interface]
PrivateKey = $(cat /etc/wireguard/${CLIENT_NAME}_privatekey)
Address = 10.0.0.2/24
DNS = 1.1.1.1

[Peer]
PublicKey = $(cat /etc/wireguard/server_publickey)
Endpoint = ${SERVER_IP}:51820
AllowedIPs = 0.0.0.0/0, ::/0
PersistentKeepalive = 25
EOF

# Add client to server config
cat >> /etc/wireguard/wg0.conf <<EOF
[Peer]
PublicKey = $(cat /etc/wireguard/${CLIENT_NAME}_publickey)
AllowedIPs = 10.0.0.2/32
EOF

# Start service
systemctl enable wg-quick@wg0
systemctl start wg-quick@wg0

# Show QR for client config (useful for mobile apps)
qrencode -t ansiutf8 < /etc/wireguard/${CLIENT_NAME}.conf

echo "WireGuard configurado. Archivo cliente: /etc/wireguard/${CLIENT_NAME}.conf"
