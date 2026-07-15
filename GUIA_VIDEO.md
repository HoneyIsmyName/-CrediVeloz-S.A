# Guía para subir el repositorio y grabar el video (EV04)

## 1. Subir el repositorio a GitHub (una sola vez)

1. Entra a https://github.com y crea un repositorio nuevo **vacío** (sin README) llamado, por ejemplo, `crediveloz-auditoria-software`.
2. Descarga y descomprime la carpeta `crediveloz-repo` que te compartió Claude.
3. Abre una terminal dentro de esa carpeta y ejecuta:

```bash
git remote add origin https://github.com/TU_USUARIO/crediveloz-auditoria-software.git
git push -u origin main
git push origin staging
git push origin feature/AUD-103-rfc-obligatorio
git push origin feature/AUD-104-cobertura-sonarqube
git push --tags
```

4. En GitHub, ve a la pestaña **Pull requests → New pull request** y crea dos PR abiertas (no las fusiones):
   - `feature/AUD-103-rfc-obligatorio` → `main` (referencia hallazgo E03)
   - `feature/AUD-104-cobertura-sonarqube` → `main` (referencia hallazgo E04)

   Estas quedan "en revisión" a propósito, para que en el video muestren cómo se ve una PR pendiente de aprobación.

## 2. Qué mostrar en el video (según el guion del informe, sección IV)

**Minuto 0:45–2:00 — Demostración en GIT:**
- Abre la pestaña **Code** y muestra el historial de commits (`git log --oneline --graph --all` en terminal, o la vista "Network"/"Insights → Network" en GitHub).
- Muestra los tags `v1.0.0-pagos` y `v1.1.0-pagos` (pestaña **Releases/Tags**) y comenta que `v1.1.0-pagos` se desplegó sin ambiente de staging (hallazgo E06).
- Abre una de las **Pull Requests fusionadas** (por ejemplo "Merge pull request #1 ... AUD-101") y muestra el mensaje que referencia el hallazgo cerrado.
- Abre una de las **Pull Requests abiertas** (AUD-103 o AUD-104) y explica que está "en revisión", pendiente de aprobación del Comité Directivo de TI o del Auditor Líder.
- Muestra la rama `staging`, creada para cerrar el hallazgo E06.

**Minuto 2:00–3:30 — Demostración en JIRA:**
(usa una cuenta gratuita de Jira Cloud y crea un tablero con columnas: Por auditar / En revisión / Hallazgo confirmado / Plan de acción / Cerrado)
- Crea tickets AUD-101 a AUD-106 replicando los hallazgos E01-E06 de `docs/hallazgos.md`.
- En cada ticket, pega el enlace al commit o PR correspondiente de GitHub (para mostrar la trazabilidad GIT↔JIRA).

**Minuto 3:30–4:30:**
- Filtra el backlog de JIRA por tipo de ticket y muestra que la mayoría son correctivos (hallazgo E05), y el nuevo ticket AUD-105 (preventivo/perfectivo) ya cerrado.

**Minuto 4:30–5:30 — Cierre:**
- Resume verbalmente los hallazgos extremos (E01, E02) ya cerrados, y los que siguen en revisión (E03, E04).

## 3. Herramienta de grabación

Cualquier grabador de pantalla sirve: OBS Studio (gratis), la grabación nativa de Windows (Win+G), o Loom. Solo necesitas voz narrando mientras navegas por GitHub y JIRA.
