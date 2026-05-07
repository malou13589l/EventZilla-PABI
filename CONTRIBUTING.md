# Contributing — EventZilla PA-BI

## Project context

This repository is part of the **PA-BI (Projet Annuel Business Intelligence)** at ESPRIT School of Engineering, academic year 2025–2026.
It is a team project. Below are the contribution guidelines for the team.

---

## Team members & responsibilities

| Member | Role | Scope |
|---|---|---|
| **Ranim Chikhrouhou** | Marketing Manager | Streamlit App, FastAPI, Power BI Marketing Dashboard, n8n Marketing Workflow |
| **Naïma Sarraj** | Financial Manager | Power BI Finance Dashboard, ML Financial Models, n8n Finance Workflow |
| **Anas Allam** | CRM Manager | Power BI CRM Dashboard, ML Classification, n8n CRM Workflow |

---

## Branch convention

| Branch | Purpose |
|---|---|
| `main` | Stable, production-ready code only |
| `dev` | Integration branch — all features merge here first |
| `feature/ranim-*` | Features by Ranim Chikhrouhou |
| `feature/naima-*` | Features by Naïma Sarraj |
| `feature/anas-*` | Features by Anas Allam |
| `fix/*` | Bug fixes |

**Example:**
```bash
git checkout -b feature/ranim-streamlit-segmentation
```

---

## Commit message convention

Use clear, descriptive messages in English:

```
[scope] short description

Examples:
[ml] add K-Means champion model (criterion E)
[api] add /predict/segmentation endpoint with JWT auth
[airflow] fix trigger_rule on Fact_SatisfactionClient
[powerbi] optimise NPS DAX measure with VAR
[n8n] update CRM webhook payload schema
[sql] add index IX_Fact_Perf_Date on Fact_PerformanceCommerciale
[docs] update README with DAG 3 scheduling details
```

---

## Pull Request process

1. Create your feature branch from `dev`
2. Commit your changes with clear messages
3. Push and open a Pull Request targeting `dev`
4. At least one other team member must review and approve
5. Merge into `dev`, then into `main` only when validated

---

## Code style

- Python: follow **PEP 8** — use `black` formatter if possible
- SQL: uppercase keywords, lowercase table/column names
- n8n: export workflows as JSON with descriptive node names (French is fine)
- Power BI: English measure names, French visual labels (as in the current report)

---

## Security reminder

⚠️ **Never commit credentials, passwords, or connection strings in plain text.**

- SQL passwords (`Ranim@Marketing2025!`, etc.) should only appear in the SQL setup script under `sql/` — not in Python source files.
- Use environment variables or a `.env` file (excluded by `.gitignore`) for sensitive config in FastAPI.

---

## Questions

Open a GitHub Issue or contact the team directly.
