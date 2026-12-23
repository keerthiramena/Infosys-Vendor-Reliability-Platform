# Vendor Reliability Intelligence Platform (VRIP)

An enterprise-grade platform for vendor risk scoring, procurement tracking, contract lifecycle management, delivery monitoring, and operational intelligence.

---

## 🏗️ Architecture Overview

```
vendor-reliability-platform/
│
├── app/                          # FastAPI Backend
│   ├── auth/                     # Authentication & Token Services
│   ├── config.py                 # Pydantic Settings & Environment
│   ├── database.py               # Async SQLAlchemy Engine & Session Factory
│   ├── dependencies.py           # Dependency Injection (Auth, DB)
│   ├── main.py                   # FastAPI Application Entry Point & Routers
│   ├── models/                   # SQLAlchemy ORM Models
│   ├── repositories/             # Data Access Layer
│   ├── routers/                  # API Endpoint Routers (v1)
│   ├── schemas/                  # Pydantic Request/Response Models
│   ├── services/                 # Business Logic & Reliability Scoring
│   └── utils/                    # Helper Functions
│
├── frontend/                     # Angular 21 Frontend Application
│   ├── src/app/pages/            # Feature Pages & Dashboards
│   │   ├── dashboard/            # Executive Overview & KPIs
│   │   ├── vendor-management/    # Vendor Catalog & Profile Management
│   │   ├── vendor-performance/   # Reliability Metrics & SLA Tracking
│   │   ├── procurement-management/ # Procurement & PO Workflows
│   │   ├── purchase-orders/      # Purchase Order Tracking
│   │   ├── contract-management/  # Contract Lifecycle & Compliance
│   │   ├── analytics/            # Risk Matrix & Spend Intelligence
│   │   ├── reports/              # Custom & Scheduled Reports
│   │   ├── communication/        # Vendor Communication Logs
│   │   ├── settings/             # System Configuration
│   │   └── auth/login/           # User Authentication
│   └── src/app/services/         # Angular HTTP Services
│
├── database/                     # PostgreSQL Schemas & Initial Dumps
├── scripts/                      # Data Migration & QA Automation Scripts
├── run.py                        # Unified Single-Command Python Runner
├── run.bat                       # Unified Single-Command Windows Batch Launcher
└── run.ps1                       # Unified Single-Command PowerShell Launcher
```

---

## ⚡ Quick Start (Single Command)

You can launch both the **FastAPI Backend** (`http://127.0.0.1:8000`) and the **Angular Frontend** (`http://localhost:4200`) simultaneously with any of the following single commands:

### Option 1: Python Launcher (Recommended)
```bash
python run.py
```

### Option 2: Windows Batch / Double-Click
```cmd
.\run.bat
```
*(Or simply double-click `run.bat` in Windows File Explorer)*

### Option 3: PowerShell Script
```powershell
.\run.ps1
```

---

## 🌐 Endpoints & URLs

| Service | URL | Description |
| :--- | :--- | :--- |
| **Angular Web App** | [http://localhost:4200](http://localhost:4200) | Main User Dashboard & Platform UI |
| **FastAPI Backend** | [http://127.0.0.1:8000](http://127.0.0.1:8000) | Root API service |
| **Swagger Interactive Docs** | [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) | Interactive OpenAPI / Swagger UI |
| **ReDoc Documentation** | [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc) | Clean API Reference |
| **Health Check** | [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health) | Service Health Status |

---

## 🛠️ Manual Individual Startup (Optional)

### Backend:
```bash
# Activate virtual environment
.\.venv\Scripts\activate

# Start uvicorn server
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

### Frontend:
```bash
cd frontend
npm start
```
