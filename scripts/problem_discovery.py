#!/usr/bin/env python3
"""Problem Discovery Agent
Placeholder: in production would scrape Reddit, StackOverflow, GitHub issues
and output a list of frequent pain points.
"""

def main():
    problems = [
        "Cómo monitorizar contenedores Docker en producción",
        "Cómo hacer backup automático en Proxmox",
        "Problemas al configurar WireGuard en servidores domésticos",
        "Hardening de servidores Linux para homelab",
        "Monitoreo de logs con Wazuh sin costos",
    ]
    for p in problems:
        print(p)

if __name__ == "__main__":
    main()
