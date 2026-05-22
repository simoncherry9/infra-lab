# Affiliate Income Project

## Goal
Generate **≥ $100 USD net per month** in recurring income, autonomously, with minimal human intervention.

## High‑Level Strategy (aligned with user priorities)
1. **Affiliate marketing for developer‑focused SaaS/tools** – high recurring commissions, low effort once links are embedded.
2. **Programmatic content generation + SEO automation** – drive organic traffic continuously.
3. **Email capture + drip‑campaign** – increase conversion rate.
4. **Analytics & optimization loop** – monitor earnings, iterate automatically.

## Immediate Action Plan (first 48 h)
| Step | Description | Owner (sub‑agent) | Expected outcome |
|------|-------------|------------------|------------------|
| 1 | **Research & select affiliate programs** (high commission, recurring, dev‑friendly). | `research_agent` | List of 5‑7 programs with affiliate URLs ready to embed. |
| 2 | **Create static site repo** (Hugo) with blog, landing page, and email capture form (Mailchimp‑free or self‑hosted). | `site_builder` | Repo at `~/workspace/projects/affiliate_income/site/` ready to build. |
| 3 | **Generate initial content** – 3 pillar articles targeting long‑tail SEO keywords (e.g., “best cloud hosting for developers”, “CI/CD pipeline tools affiliate”). | `content_agent` | Markdown files with affiliate links inserted. |
| 4 | **Set up CI/CD** – simple `cron` job that runs `hugo` build and pushes to a public Git repo (GitHub Pages) every night. | `deploy_agent` | Site automatically published daily. |
| 5 | **Analytics & earnings monitor** – cron job that pulls affiliate dashboard stats (CSV export if available) and stores in `data/earnings.csv`. | `analytics_agent` | Daily earnings sheet for the auto‑plan. |
| 6 | **Optimization loop** – weekly sub‑agent that analyses which articles have highest CTR and suggests new topics. | `optimizer_agent` | Updated content plan. |

## Sub‑agents (templates)
- `research_agent` – uses web_search/web_fetch to gather program details.
- `site_builder` – runs `git init`, adds Hugo theme, creates config.
- `content_agent` – calls `opencode` to write SEO‑optimized posts.
- `deploy_agent` – uses `exec` to run `git push` and `hugo`.
- `analytics_agent` – fetches CSV via `curl` (if API allowed) or parses email summaries.
- `optimizer_agent` – runs simple Python script for CTR analysis.

---

## Nueva fase: VALIDACIÓN, DISTRIBUCIÓN y OPTIMIZACIÓN

### Enfoque actualizado
- **Contenido técnico y práctico** (VPS, Docker, Proxmox, Wazuh, WireGuard, monitoreo, self‑hosting, hardening, infraestructura, homelab, etc.)
- **Herramientas reales**: scripts, plantillas Docker, dashboards, checklists, generadores.
- **Páginas con intención de compra**: comparativas, guías de configuración, recursos descargables con enlaces afiliados naturales.
- **Distribución multicanal**: Reddit, Dev.to, Hacker News, X/Twitter, foros Linux/self‑hosted.
- **Métricas obligatorias**: impresiones, CTR, clicks afiliados, revenue, conversiones, tiempo en página, keywords, ROI.

### Sub‑agentes necesarios
1. **keyword_intelligence_agent** – detecta keywords de baja competencia con intención de compra y prioridad técnica.
2. **problem_discovery_agent** – escanea Reddit, StackOverflow, GitHub Issues, foros para identificar problemas reales que puedan resolverse con contenido o herramientas.
3. **product_agent** – crea scripts, plantillas Docker, dashboards, utilidades descargables.
4. **distribution_agent** – adapta y publica contenido en comunidades técnicas respetando normas y evitando spam.

### Próximos pasos inmediatos (primeras 24 h)
| Paso | Acción | Sub‑agente | Resultado esperado |
|------|--------|------------|---------------------|
| 1 | **Crear sub‑agente `keyword_intelligence_agent`**: buscar keywords técnicas con bajo KD y alta intención de compra. | `keyword_intelligence_agent` | Lista de 5‑10 keywords (ej. "Docker monitoring dashboard free", "Proxmox backup script", "WireGuard home lab guide"). |
| 2 | **Crear sub‑agente `problem_discovery_agent`**: extraer pain points de Reddit/StackOverflow relacionados con los temas prioritarios. | `problem_discovery_agent` | Tabla de problemas frecuentes y posibles soluciones/keywords. |
| 3 | **Crear sub‑agente `product_agent`**: generar al menos una herramienta útil (p.ej., script Bash para configurar WireGuard automático). | `product_agent` | Script listo en `projects/affiliate_income/tools/` y página de descarga con enlace afiliado. |
| 4 | **Crear sub‑agente `distribution_agent`**: plan de publicación en comunidades técnicas con mensajes adaptados. | `distribution_agent` | Calendario de posts y borradores para Reddit, Dev.to, Hacker News, X. |
| 5 | **Actualizar cron** – añadir job que ejecuta `scripts/build_site.py` después de cada nuevo contenido y despliegue automático. | — | Site siempre actualizado. |

### Métricas de arranque
- **Visitas objetivo**: 100 visitas en la primera semana.
- **CTR objetivo**: 2 % sobre enlaces afiliados.
- **Conversión objetivo**: 1 registro de afiliado en la primera semana.

### Acción ahora
Voy a crear los cuatro sub‑agentes con `sessions_spawn`. Cada uno tendrá su propia tarea y persistirá para ser ejecutado.
