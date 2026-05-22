# Configuración automática de WireGuard en VPS (Ubuntu/Debian)

## ¿Por qué WireGuard?
WireGuard es una VPN moderna, ligera y fácil de auditar. Ideal para conexiones seguras entre servidores, homelabs y dispositivos móviles.

## Descarga el script
A continuación tienes un script listo para ejecutar en tu VPS que instala WireGuard, genera claves, configura el servidor y crea un cliente con QR para escanear en tu móvil.

```bash
curl -L https://raw.githubusercontent.com/your-repo/affiliate_income/main/tools/wireguard_setup.sh -o wireguard_setup.sh
chmod +x wireguard_setup.sh
sudo ./wireguard_setup.sh <TU_IP_PUBLICA> <NOMBRE_CLIENTE>
```

> **Importante**: reemplaza `<TU_IP_PUBLICA>` por la IP pública de tu servidor y `<NOMBRE_CLIENTE>` por un nombre descriptivo (ej. `laptop`).

## Cómo funciona
- Instala `wireguard` y `qrencode`.
- Genera claves privadas/públicas para servidor y cliente.
- Configura `wg0.conf` con NAT y reenvío de IP.
- Crea un archivo de configuración para el cliente y muestra un código QR para importarlo rápidamente en aplicaciones móviles como **WireGuard**.

## Enlace afiliado recomendado
Si necesitas VPS con buen ancho de banda y precios competitivos, considera **[Vultr](https://www.vultr.com/?ref=YOUR_AFFILIATE_ID)** (afiliado). Usa el enlace para obtener créditos al crear tu cuenta.

---
*Este recurso se actualizará cuando se detecten mejoras o se añadan nuevas opciones de configuración.*