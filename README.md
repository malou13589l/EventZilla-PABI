# EventZilla — Intelligent Event Analytics Platform

<div align="center">

<br/>

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend%20ML-009688?style=flat-square&logo=fastapi)
![Power BI](https://img.shields.io/badge/Power%20BI-3%20Dashboards-F2C811?style=flat-square&logo=powerbi&logoColor=black)
![Streamlit](https://img.shields.io/badge/Streamlit-ML%20Studio-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Apache Airflow](https://img.shields.io/badge/Apache%20Airflow-ETL%20Orchestration-017CEE?style=flat-square&logo=apacheairflow)
![SQL Server](https://img.shields.io/badge/SQL%20Server-DW__eventzella-CC2927?style=flat-square&logo=microsoftsqlserver)
![n8n](https://img.shields.io/badge/n8n-MLOps%20Automation-EA4B71?style=flat-square)
![Talend](https://img.shields.io/badge/Talend-Open%20Studio%208.0.1-FF6D00?style=flat-square)

**PA-BI Project · 4ERP-BI · ESPRIT School of Engineering · 2025–2026**

> *A full-stack Business Intelligence & Machine Learning platform that transforms raw event management data into actionable decisions for Marketing, Finance & CRM teams.*

</div>

---

## 📋 Table of Contents

1. [Project Overview](#-project-overview)
2. [Team & Decision-Makers](#-team--decision-makers)
3. [System Architecture](#-system-architecture)
4. [Data Warehouse — DW\_eventzella](#-data-warehouse--dw_eventzella)
5. [ETL Pipeline — Talend + Airflow](#-etl-pipeline--talend--airflow)
6. [Machine Learning Models](#-machine-learning-models)
7. [FastAPI — ML Backend](#-fastapi--ml-backend)
8. [Streamlit Application](#-streamlit-application)
9. [Power BI Dashboards](#-power-bi-dashboards)
10. [MLOps — n8n Workflows](#-mlops--n8n-workflows)
11. [SQL Server RLS Security](#-sql-server-rls-security)
12. [Performance Audit](#-performance-audit)
13. [Installation & Launch](#-installation--launch)
14. [Project Structure](#-project-structure)
15. [SDG Alignment](#-sdg-alignment)

---

## 🎯 Project Overview

EventZilla solves a critical gap in the event management industry: organizers have **no centralized, intelligent view of their operations**.

| Pain Point | EventZilla Solution |
|---|---|
| Data scattered across systems | Centralized `DW_eventzella` Data Warehouse |
| No cancellation forecasting | Random Forest classification model (Champion C) |
| Manual financial reporting | Ridge Regression (R²≈1.0) + Holt time-series (MAPE≈6.1%) |
| No client segmentation | K-Means clustering — 3 loyalty profiles (Champion E) |
| Siloed Marketing / Finance / CRM teams | 3 dedicated Power BI dashboards with SQL Server RLS |
| Manual prediction workflows | n8n MLOps — 3 fully automated pipelines with JWT auth |

---

## 👥 Team & Decision-Makers

| Full Name | Role | SQL Login | JWT Role | Dashboard |
|---|---|---|---|---|
| **Ranim Chikhrouhou** | Responsable Marketing | `ranim_chikhrouhou` | `marketing_manager` | Marketing Dashboard |
| **Naïma Sarraj** | Responsable Financière | `naima_sarraj` | `financial_manager` | Finance Dashboard |
| **Anas Allam** | Responsable Relation Client | `anas_allam` | `crm_manager` | CRM Dashboard |

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          EVENTZELLA — FULL ARCHITECTURE                         │
├──────────────┬───────────────────┬──────────────────┬────────────┬─────────────┤
│ DATA SOURCES │    ETL LAYER      │  DATA WAREHOUSE  │  ML LAYER  │  BI & APP   │
│              │                   │                  │            │             │
│ SQL Server   │ Talend ODS 8.0.1  │  DW_eventzella   │  FastAPI   │  Power BI   │
│ Web Scraping │ Apache Airflow    │  3 Fact Tables   │  Port 8000 │  Streamlit  │
│ (4 sources)  │ 3 DAGs (Docker)   │  10 Dimensions   │  JWT Auth  │  n8n MLOps  │
│              │                   │  Server:ASUSRANIM│  4 Models  │  Port 5678  │
└──────────────┴───────────────────┴──────────────────┴────────────┴─────────────┘
```

**Full technology stack:**

| Layer | Technologies |
|---|---|
| ETL | Talend Open Studio for Data Integration 8.0.1, Apache Airflow 2.x (Docker) |
| Data Warehouse | SQL Server — `DW_eventzella` on server `ASUSRANIM` |
| Machine Learning | Python 3.10+, Scikit-learn, Random Forest, Ridge, K-Means, Holt (statsmodels) |
| Backend API | FastAPI, Uvicorn, JWT (8h token), pyodbc |
| Frontend App | Streamlit — EventZilla ML Studio |
| BI Dashboards | Power BI Desktop, DAX, Azure Maps |
| MLOps | n8n (4 workflows — cron, webhook, error handler) |
| Security | SQL Server RLS, per-role DB users, `AppUsers` table |

---

## 🗄️ Data Warehouse — DW\_eventzella

**Server:** `ASUSRANIM` | **Database:** `DW_eventzella`

### Dimension Tables (10)

| Table | Description | FK Used By |
|---|---|---|
| `DimDate` | Calendar dates + public holidays | All 3 facts |
| `DimEvent` | Event types & attributes | Fact\_Perf, Fact\_Finance |
| `DimBeneficiary` | Client / beneficiary profiles | Fact\_Perf |
| `DimProvider` | Service providers | All 3 facts |
| `DimServiceCategory` | Service categories & subcategories | All 3 facts |
| `DimReservation` | Reservation status & details | Fact\_Perf, Fact\_Client |
| `DimVisitors` | Visitor counts per event | Fact\_Perf |
| `DimFeedback` | Client evaluations & NPS scores | Fact\_Client |
| `DimComplaint` | Complaint tracking & resolution | Fact\_Client |
| `DimBenchmarkPrice` | Market benchmark prices (web-scraped) | Fact\_Finance |

### Fact Tables (3)

| Fact Table | Business Purpose | Required Dimensions |
|---|---|---|
| `Fact_PerformanceCommerciale` | Commercial KPIs — bookings, revenue, client segmentation | DimDate, DimEvent, DimReservation, DimBeneficiary, DimServiceCategory, DimProvider, DimVisitors |
| `Fact_RentabiliteFinanciere` | Financial profitability — margins, price vs benchmark | DimDate, DimEvent, DimServiceCategory, DimBenchmarkPrice, DimProvider |
| `Fact_SatisfactionClient` | CRM — NPS, complaints, resolution tracking | DimDate, DimProvider, DimServiceCategory, DimReservation, DimFeedback, DimComplaint |

### ML SQL Views

```sql
-- Used by Marketing & CRM workflows (Random Forest + K-Means)
SELECT * FROM dbo.SQL_ML_PERFORMANCE_WIDE;

-- Used by Finance workflow (Ridge Regression + Holt)
SELECT * FROM dbo.SQL_ML_FINANCIAL_WIDE;
```

> Full view definitions in [`sql/Scripts_SQL_RLS.sql`](sql/Scripts_SQL_RLS.sql) — Parties 4A & 4B.

---

## 🔄 ETL Pipeline — Talend + Airflow

**ETL Tool:** Talend Open Studio for Data Integration 8.0.1
**Orchestrator:** Apache Airflow 2.x running in Docker
**Airflow UI:** `http://localhost:8080`

### DAG 1 — `eventzella_master_sa` (Staging Area)

| Property | Value |
|---|---|
| Schedule | Daily at `02:00` — cron: `0 2 * * *` |
| Total tasks | 15 |
| Estimated duration | ~12 minutes |
| Retries | 2 — delay: 5 min |
| Alert on failure | `ranim.chikhrouhou@esprit.tn` (`email_on_failure=True`) |

```
start_pipeline_sa
       │
check_sa_connection
       │
       ├── [PARALLEL — Business Sources]
       │     ├── extract_Beneficiary        ├── extract_Event
       │     ├── extract_Reservation        ├── extract_Provider
       │     ├── extract_Category           ├── extract_SubCategory
       │     ├── extract_Visitors           ├── extract_Complaint
       │     ├── extract_Evaluation         ├── extract_Dates
       │     └── extract_MarketingSpend
       │
       ├── [PARALLEL — Web Scraping]
       │     ├── scrape_BenchmarkingPrice   ├── scrape_Holidays
       │     ├── scrape_Venues              └── scrape_Tendances
       │
load_SA_Eventzella
       │
end_pipeline_sa
```

### DAG 2 — `eventzella_master_etl` (Data Warehouse Load)

| Property | Value |
|---|---|
| Schedule | Daily at `04:00` — cron: `0 4 * * *` |
| Total tasks | 15 |
| Estimated duration | ~8 minutes |
| Retries | 2 — delay: 5 min |
| Fact trigger rule | `ALL_SUCCESS` — facts load only after all 10 dimensions succeed |

```
start_pipeline_etl
       │
create_DW_eventzalla
       │
       ├── [PARALLEL — 10 Dimensions]
       │     ├── load_Dim_Date              ├── load_Dim_Event
       │     ├── load_Dim_Beneficiary       ├── load_Dim_Provider
       │     ├── load_Dim_ServiceCategory   ├── load_Dim_Reservation
       │     ├── load_Dim_Visitors          ├── load_Dim_Feedback
       │     ├── load_Dim_Complaint         └── load_Dim_BenchmarkPrice
       │
       ├── [PARALLEL — 3 Fact Tables]  ← trigger_rule=ALL_SUCCESS
       │     ├── load_Fact_PerformanceCommerciale
       │     │     └── depends on: Date, Event, Reservation, Beneficiary,
       │     │                     ServiceCategory, Provider, Visitors
       │     ├── load_Fact_RentabiliteFinanciere
       │     │     └── depends on: Date, Event, ServiceCategory, Benchmark, Provider
       │     └── load_Fact_SatisfactionClient
       │           └── depends on: Date, Provider, ServiceCategory,
       │                           Reservation, Feedback, Complaint
       │
end_pipeline_etl
```

### DAG 3 — `eventzella_master_global` (Full Orchestrator)

| Property | Value |
|---|---|
| Schedule | Weekly — Sunday at `01:00` — cron: `0 1 * * 0` |
| Total duration | ~20 minutes (full SA → ETL pipeline) |
| Retry | 1 — delay: 10 min |

```
start_global_pipeline
       │
trigger_Master_SA ──(awaits success)──► trigger_Master_ETL
       │
end_global_pipeline
```

### Talend ↔ Airflow Task Mapping

| Talend Job | Airflow Task ID | DAG |
|---|---|---|
| `SA_Eventzella` | `load_SA_Eventzella` | master\_sa |
| `Beneficiary` | `extract_Beneficiary` | master\_sa |
| `Benchmarking_price_scrapped` | `scrape_BenchmarkingPrice` | master\_sa |
| `Holidays_scrapp` | `scrape_Holidays` | master\_sa |
| `DW_eventzalla` | `create_DW_eventzalla` | master\_etl |
| `Dim_dates` | `load_Dim_Date` | master\_etl |
| `Dim_BenchmarkPrice` | `load_Dim_BenchmarkPrice` | master\_etl |
| `Fact_performance_commerciale` | `load_Fact_PerformanceCommerciale` | master\_etl |
| `Fact_Rentab_finan` | `load_Fact_RentabiliteFinanciere` | master\_etl |
| `Fact_satisfaction_client` | `load_Fact_SatisfactionClient` | master\_etl |
| `Master_SA` | `trigger_Master_SA` | master\_global |
| `Master_ETL` | `trigger_Master_ETL` | master\_global |

### Launch Airflow (Docker)

```bash
docker compose -f airflow/docker-compose.yml up -d airflow-webserver airflow-scheduler
# UI: http://localhost:8080
```

---

## 🤖 Machine Learning Models

All 4 models are deployed and served via **FastAPI** on port `8000`.
Selection was performed using champion criteria A–F.

| Model | Type | Champion | Key Metric | Decision-Makers |
|---|---|---|---|---|
| **Random Forest** | Classification | **Criterion C** | F1 Score: `0.402` | Marketing, CRM |
| **Ridge Regression** | Regression | **Criterion D** | R²: `≈ 1.0` | Finance, Marketing |
| **K-Means Clustering** | Segmentation | **Criterion E** | 3 loyalty clusters | Marketing, CRM |
| **Holt Model** | Time Series | **Criterion F** | MAPE: `≈ 6.1%` | Finance |

### Input Schema — Classification & Regression (POST body)

```json
{
  "id_date": 1,
  "id_event": 42,
  "id_servicecategory": 3,
  "id_benchmark": 2,
  "id_provider": 7,
  "final_price": 800,
  "service_price": 700,
  "benchmark_avg_price": 900,
  "event_budget": 1000,
  "cal_month": 4,
  "cal_year": 2024,
  "quarter": 2
}
```

---

## ⚡ FastAPI — ML Backend

**Base URL:** `http://localhost:8000`
**Interactive docs (Swagger):** `http://localhost:8000/docs`
**Auth:** JWT token — 8h expiry — based on SQL Server `AppUsers` table

### Endpoints

| Endpoint | Method | Model | Roles |
|---|---|---|---|
| `/auth/login` | POST | — Authentication | All |
| `/predict/classification` | POST | Random Forest (C) | marketing\_manager, crm\_manager |
| `/predict/regression` | POST | Ridge Regression (D) | financial\_manager, marketing\_manager |
| `/predict/segmentation/{type}` | POST | K-Means (E) | marketing\_manager, crm\_manager |
| `/predict/timeseries` | GET `?horizon=3` | Holt (F) | financial\_manager |
| `/metrics` | GET | All models — JSON metrics | All |

### Authentication Flow

```bash
# Step 1 — Get JWT token
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "ranim_chikhrouhou", "password": "Ranim@Marketing2025!"}'
# Returns: { "access_token": "eyJ...", "role": "marketing_manager" }

# Step 2 — Use token in requests
curl -X POST http://localhost:8000/predict/classification \
  -H "Authorization: Bearer eyJ..." \
  -H "Content-Type: application/json" \
  -d '{"id_date":1,"id_event":42,...}'
```

---

## 🖥️ Streamlit Application — EventZilla ML Studio

**URL:** `http://localhost:8501`

The Streamlit app provides a graphical interface for:
- Role-based login (Marketing / Finance / CRM)
- Business Analytics KPIs pulled from `DW_eventzella`
- Live ML predictions through FastAPI endpoints
- Model performance metrics visualization (F1, R², MAPE)
- Interactive charts and segmentation results

```bash
# Launch
python -m streamlit run ML/streamlit_app.py
```

---

## 📊 Power BI Dashboards

**File:** `PABIRanimForNaima.pbix`
**Database connection:** SQL Server `ASUSRANIM` → `DW_eventzella`
**Security:** Row-Level Security (RLS) — each user sees only their role's data

### Marketing Dashboard — `ranim_chikhrouhou`

| Visual | Source / Model |
|---|---|
| Client Segmentation | K-Means (3 clusters — loyalty profiles) |
| Reservation Classification | Random Forest — cancellation risk |
| Campaign ROI Analysis | `Fact_PerformanceCommerciale` |
| Loyalty Cohort Breakdown | `DimBeneficiary` + `DimReservation` |
| Venue Density by Region | Azure Maps + `DimEvent` — 742 ms |

### Finance Dashboard — `naima_sarraj`

| Visual | Source / Model |
|---|---|
| Revenue Forecast (3 months) | Holt Model — MAPE ≈ 6.1% |
| Final Price Prediction | Ridge Regression — R² ≈ 1.0 |
| Profitability by Event Type | `Fact_RentabiliteFinanciere` |
| Benchmark Price Comparison | `DimBenchmarkPrice` (scraped) |
| Weekly P&L Report | `Fact_RentabiliteFinanciere` + `DimDate` |

### CRM Dashboard — `anas_allam`

| Visual | Source / Model | Render Time |
|---|---|---|
| Net Promoter Score (NPS) | `DimFeedback` — complex DAX | 975 ms |
| Complaint Resolution Rate | `Fact_SatisfactionClient` | **1,037 ms** ⚠️ |
| Total Complaints Received | `Fact_SatisfactionClient` | **1,010 ms** ⚠️ |
| Cancellation Risk Alerts | Random Forest (RF) | — |
| Provider Complaints vs Resolution | `lineStackedColumnComboChart` | 932 ms |
| Resolution Status Breakdown | `donutChart` | 925 ms |

---

## ⚙️ MLOps — n8n Workflows

**n8n UI:** `http://localhost:5678`

All 4 workflows follow the same pattern:
```
[Trigger] → Login JWT → Predict Model 1 → Predict Model 2 → Merge Results → Save JSON
                                                                                  ↓
                                                                          Error Handler
                                                                       (email alert to team)
```

### Workflow 1 — Marketing (`workflow_marketing.json`)
**Trigger:** Schedule — daily at `08:00` | **User:** `ranim_chikhrouhou`

| Node | n8n Type | Action |
|---|---|---|
| Déclencheur Quotidien 08h00 | Schedule Trigger | Fires every day at 08:00 |
| Login API — Ranim | HTTP Request POST | `/auth/login` → JWT token |
| Segmentation Bénéficiaires | HTTP Request POST | `/predict/segmentation/beneficiaire` → K-Means (E) |
| Classification Statut Réservation | HTTP Request POST | `/predict/classification` → Random Forest (C) |
| Fusionner Résultats | Code (JavaScript) | Consolidates both predictions |
| Sauvegarder Prédictions Marketing | Write Binary File | `n8n/results/marketing_predictions_YYYY-MM-DD.json` |
| Vérifier Succès | IF Node | Triggers alert if prediction is empty |

### Workflow 2 — Finance (`workflow_finance.json`)
**Trigger:** Schedule — weekly Monday at `07:00` | **User:** `naima_sarraj`

| Node | n8n Type | Action |
|---|---|---|
| Déclencheur Hebdo Lundi 07h00 | Schedule Trigger | Weekly financial report |
| Login API — Naïma | HTTP Request POST | `/auth/login` → JWT token |
| Prédiction Montant Final (Ridge) | HTTP Request POST | `/predict/regression` → R² ≈ 1.0 |
| Prévision CA Mensuel (Holt) | HTTP Request GET | `/predict/timeseries?horizon=3` → MAPE ≈ 6.1% |
| Fusionner Résultats Finance | Code (JavaScript) | Consolidated financial report |
| Sauvegarder Rapport Finance | Write Binary File | `n8n/results/finance_predictions_YYYY-MM-DD.json` |

### Workflow 3 — CRM (`workflow_crm.json`)
**Trigger:** Webhook — real-time event | **User:** `anas_allam`

| Node | n8n Type | Action |
|---|---|---|
| Webhook — Événement CRM | Webhook POST | `/webhook-test/eventzilla-crm-trigger` |
| Login API — Anas | HTTP Request POST | `/auth/login` → JWT token |
| Anticipation Annulation (RF) | HTTP Request POST | `/predict/classification` → cancellation status |
| Segment Fidélité Client | HTTP Request POST | `/predict/segmentation/beneficiaire` |
| Analyse CRM + Recommandation | Code (JavaScript) | Generates alert if `status = cancelled` |
| Sauvegarder Analyse CRM | Write Binary File | `n8n/results/crm_predictions_YYYY-MM-DD_HH-mm.json` |

### Workflow 4 — Error Handler (`workflow_error_handler.json`)
**Trigger:** Error Trigger — catches errors from all 3 workflows

| Node | n8n Type | Action |
|---|---|---|
| Error Trigger | Error Trigger | Captures any error in the 3 workflows |
| Formater Message Erreur | Code (JavaScript) | Formats alert: workflow / node / message / timestamp |
| Notification Email Erreur | Email Send | Sends alert to team |

**Error Handler JavaScript code:**
```javascript
const err = $json;
const workflow = err.workflow?.name ?? 'Workflow inconnu';
const node     = err.execution?.lastNodeExecuted ?? 'N/A';
const message  = err.execution?.error?.message ?? 'Erreur inconnue';
const ts       = new Date().toISOString();
return [{
  json: {
    workflow, node, message, timestamp: ts,
    resume_url: 'http://localhost:5678/executions'
  }
}];
```

### Import Workflows into n8n
```
1. Open http://localhost:5678
2. Click "+" → New Workflow
3. Menu "..." (3 dots) → Import from File
4. Select workflow_marketing.json  → Save
5. Repeat for workflow_finance.json, workflow_crm.json, workflow_error_handler.json
6. In each workflow: Settings → Error Workflow → select "EventZilla — Error Handler"
```

### Test CRM Webhook (manual trigger)
```bash
curl -X POST "http://localhost:5678/webhook-test/eventzilla-crm-trigger" \
  -H "Content-Type: application/json" \
  -d '{
    "event": "test",
    "id_date": 1,
    "id_event": 42,
    "id_servicecategory": 3,
    "id_benchmark": 2,
    "id_provider": 7,
    "final_price": 800,
    "service_price": 700,
    "benchmark_avg_price": 900,
    "event_budget": 1000,
    "cal_month": 4,
    "cal_year": 2024,
    "quarter": 2
  }'
```

### Generated output files
```
n8n/results/
├── marketing_predictions_2026-04-16.json
├── finance_predictions_2026-04-16.json
└── crm_predictions_2026-04-16_08-30.json
```

---

## 🔐 SQL Server RLS Security

**Script:** [`sql/Scripts_SQL_RLS.sql`](sql/Scripts_SQL_RLS.sql)
**Server:** `ASUSRANIM` | **Database:** `DW_eventzella`

The script is organized in 5 parts:

| Part | Content |
|---|---|
| **Part 1** | Server-level logins (3 SQL logins) |
| **Part 2** | DB users + application roles (`role_marketing`, `role_finance`, `role_crm`) |
| **Part 3** | `AppUsers` table — read by FastAPI for JWT role assignment |
| **Part 4A** | ML views: `SQL_ML_PERFORMANCE_WIDE`, `SQL_ML_FINANCIAL_WIDE` |
| **Part 4B** | GRANT permissions per role — based on FK dependencies |
| **Part 5** | Verification queries — confirms everything is correctly set up |

### Role → Table Mapping

| SQL Role | Fact Table | ML View | JWT Role |
|---|---|---|---|
| `role_marketing` | `Fact_PerformanceCommerciale` + 7 dims | `SQL_ML_PERFORMANCE_WIDE` | `marketing_manager` |
| `role_finance` | `Fact_RentabiliteFinanciere` + 5 dims | `SQL_ML_FINANCIAL_WIDE` | `financial_manager` |
| `role_crm` | `Fact_SatisfactionClient` + 6 dims | `SQL_ML_PERFORMANCE_WIDE` | `crm_manager` |

### Credentials

| User | SQL Login | Password | JWT Role |
|---|---|---|---|
| Ranim Chikhrouhou | `ranim_chikhrouhou` | `Ranim@Marketing2025!` | `marketing_manager` |
| Naïma Sarraj | `naima_sarraj` | `Naima@Finance2025!` | `financial_manager` |
| Anas Allam | `anas_allam` | `Anas@CRM2025!` | `crm_manager` |

### Setup
```sql
-- Run in SQL Server Management Studio as admin (sa or Windows Auth)
-- File: sql/Scripts_SQL_RLS.sql
-- Expected output: 5 confirmation messages + 4 verification SELECT results
```

---

## 📈 Performance Audit

**Tool:** Power BI Performance Analyzer
**Raw data:** [`audit/PowerBIPerformanceData.json`](audit/PowerBIPerformanceData.json) — 1,574,476 bytes
**Full report:** [`audit/RAPPORT_PERFORMANCE_AUDIT.md`](audit/RAPPORT_PERFORMANCE_AUDIT.md)

### Global Statistics

| Metric | Measured Value | Threshold | Status |
|---|---|---|---|
| Total events analyzed | 7,272 | — | — |
| Total visuals measured | 744 | — | — |
| Slowest visual | **1,037 ms** | < 1,000 ms | ❌ Exceeds |
| Fastest visual | **24 ms** | — | ✅ Excellent |
| Average render per visual | **359 ms** | < 500 ms | ✅ Acceptable |
| Slowest DAX query | **860 ms** | < 500 ms | ⚠️ High |
| Average DAX query | **172 ms** | < 300 ms | ✅ Good |
| Visuals > 1,000 ms | **3 visuals** | 0 ideally | ❌ |
| Visuals > 300 ms | **391 visuals** | Minimize | ⚠️ |
| Visuals ≤ 300 ms | **353 visuals (47%)** | Maximize | ✅ |

### Top 3 Critical Visuals (> 1,000 ms)

| Rank | Visual | Type | Duration | Dashboard |
|---|---|---|---|---|
| 1 | Complaints Resolution Rate | `cardVisual` | **1,037 ms** | CRM |
| 2 | Total Complaints Received | `cardVisual` | **1,010 ms** | CRM |
| 3 | Reservations Cancellation Rate | `cardVisual` | **1,006 ms** | Performance Commerciale |

### DAX Query Distribution

| Range | Share | Status |
|---|---|---|
| < 100 ms | ~40% | ✅ |
| 100–300 ms | ~35% | ✅ |
| 300–500 ms | ~15% | ⚠️ |
| > 500 ms | ~10% | ❌ |

### Optimisation SQL (recommended)

```sql
-- Speeds up Marketing KPIs on Fact_PerformanceCommerciale
CREATE NONCLUSTERED INDEX IX_Fact_Perf_Date
    ON Fact_PerformanceCommerciale (id_date)
    INCLUDE (final_price, id_reservation);

-- Speeds up CRM KPIs on Fact_SatisfactionClient
CREATE NONCLUSTERED INDEX IX_Fact_Satisf_Complaint
    ON Fact_SatisfactionClient (id_complaint, id_date)
    INCLUDE (id_feedback, id_provider);

-- Speeds up Finance KPIs on Fact_RentabiliteFinanciere
CREATE NONCLUSTERED INDEX IX_Fact_Fin_Benchmark
    ON Fact_RentabiliteFinanciere (id_benchmark, id_servicecategory)
    INCLUDE (final_price);
```

### Optimised DAX — NPS Measure

```dax
-- BEFORE (slow): direct calculation
Net Promoter Score =
DIVIDE(
    COUNTROWS(FILTER(Fact_SatisfactionClient, Fact_SatisfactionClient[rating] >= 9)) -
    COUNTROWS(FILTER(Fact_SatisfactionClient, Fact_SatisfactionClient[rating] <= 6)),
    COUNTROWS(Fact_SatisfactionClient)
) * 100

-- AFTER (optimised): using VAR to avoid repeated scans
Net Promoter Score Optimisé =
VAR TotalRepondants = COUNTROWS(Fact_SatisfactionClient)
VAR Promoteurs = CALCULATE(COUNTROWS(Fact_SatisfactionClient),
                           Fact_SatisfactionClient[rating] >= 9)
VAR Detracteurs = CALCULATE(COUNTROWS(Fact_SatisfactionClient),
                            Fact_SatisfactionClient[rating] <= 6)
RETURN
    IF(TotalRepondants = 0, BLANK(),
       DIVIDE(Promoteurs - Detracteurs, TotalRepondants) * 100)
```

---

## 🚀 Installation & Launch

### Prerequisites

- Python 3.10+
- SQL Server with `DW_eventzella` restored on server `ASUSRANIM`
- Node.js / npm — for n8n
- Docker Desktop — for Apache Airflow

### Step 1 — Navigate to project directory

```bash
cd "c:\Users\ranim\Downloads\PI BI NEW"
```

### Step 2 — Install Python dependencies

```bash
python -m pip install -r ML/requirements.txt
```

### Step 3 — Start FastAPI (Terminal 1)

```bash
python -m uvicorn ML.api.main:app --reload --port 8000
# Swagger UI: http://localhost:8000/docs
```

### Step 4 — Start Streamlit (Terminal 2)

```bash
python -m streamlit run ML/streamlit_app.py
# App: http://localhost:8501
```

### Step 5 — Start n8n (Terminal 3)

```bash
start_n8n.bat
# or: n8n start
# UI: http://localhost:5678
```

### Step 6 — Start Airflow (Docker — Terminal 4)

```bash
docker compose -f airflow/docker-compose.yml up -d airflow-webserver airflow-scheduler
# UI: http://localhost:8080
```

### Quick one-click launch (API + Streamlit)

```bash
start_api.bat
```

### Service URLs Summary

| Service | URL |
|---|---|
| FastAPI (Swagger) | http://localhost:8000/docs |
| Streamlit App | http://localhost:8501 |
| n8n MLOps | http://localhost:5678 |
| Airflow DAGs | http://localhost:8080 |

---

## 📁 Project Structure

```
EventZilla-PABI/
│
├── README.md
├── PABIRanimForNaima.pbix              # Power BI report — 3 dashboards (Marketing, Finance, CRM)
├── start_api.bat                       # One-click: FastAPI + Streamlit
├── start_n8n.bat                       # Launch n8n MLOps server
│
├── ML/                                 # Machine Learning core
│   ├── api/
│   │   └── main.py                     # FastAPI — 6 endpoints + JWT auth
│   ├── models/                         # Trained & saved ML models
│   │   ├── random_forest_champion.pkl  # Criterion C — F1: 0.402
│   │   ├── ridge_regression_champion.pkl # Criterion D — R²≈1.0
│   │   ├── kmeans_champion.pkl         # Criterion E — 3 clusters
│   │   └── holt_champion.pkl           # Criterion F — MAPE≈6.1%
│   ├── streamlit_app.py                # EventZilla ML Studio UI
│   ├── schema_eventzella.py            # SQL_ML_PERFORMANCE_WIDE / SQL_ML_FINANCIAL_WIDE
│   └── requirements.txt
│
├── airflow/                            # ETL Orchestration (Docker)
│   ├── docker-compose.yml
│   └── dags/
│       ├── eventzella_master_sa.py     # DAG 1 — Staging Area (daily 02:00)
│       ├── eventzella_master_etl.py    # DAG 2 — DW Load (daily 04:00)
│       └── eventzella_master_global.py # DAG 3 — Full orchestrator (Sunday 01:00)
│
├── n8n/                                # MLOps Automation
│   ├── workflow_marketing.json         # Daily 08:00 — K-Means (E) + RF (C)
│   ├── workflow_finance.json           # Weekly Mon 07:00 — Ridge (D) + Holt (F)
│   ├── workflow_crm.json               # Webhook real-time — RF (C) + K-Means (E)
│   ├── workflow_error_handler.json     # Centralized error handler (email alert)
│   └── results/                        # Auto-generated prediction output files
│       └── *.json
│
├── sql/                                # SQL Server scripts
│   └── Scripts_SQL_RLS.sql             # Full RLS setup — logins, roles, views, GRANTs (5 parts)
│
├── audit/                              # Performance & ETL audit reports
│   ├── RAPPORT_AUDIT_ETL.md            # ETL pipeline audit — DAGs, Talend, scheduling
│   ├── RAPPORT_PERFORMANCE_AUDIT.md    # Power BI performance audit — 744 visuals
│   └── PowerBIPerformanceData.json     # Raw Power BI Performance Analyzer export
│
└── docs/                               # Documentation & presentation assets
    ├── EventZilla_Presentation.pptx
    ├── EventZilla_Rapport_Final.pdf
    ├── EventZilla_Flyer.png
    └── assets/
        ├── logo.png
        └── cover.png
```

---

## 🌍 SDG Alignment

| Goal | Link to EventZilla |
|---|---|
| **SDG 8** — Decent Work & Economic Growth | Automates repetitive manual reporting tasks; improves productivity for event management teams |
| **SDG 9** — Industry, Innovation & Infrastructure | Introduces ML/BI pipeline innovation in the event sector; replaces manual processes with automated, scalable infrastructure |
| **SDG 11** — Sustainable Cities & Communities | Geographic venue analysis using Azure Maps; supports smart, data-driven urban event planning |

---

<div align="center">

**EventZilla** · PA-BI Project · 4ERP-BI · ESPRIT School of Engineering · 2025–2026

*From raw data to smart decisions.*

</div>
