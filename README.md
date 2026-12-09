# EVERKEEP

**Permanent history of everything you own.**

Everkeep is a local-first personal asset archive. It keeps purchase details, warranties, maintenance history, documents and value changes in one calm, premium interface — with no account, no cloud and no subscription.

Built as a zero-budget MVP with React, FastAPI and SQLite. Everything lives on your machine.

---

## Highlights

- **Dashboard** — portfolio value, purchase spend, warranty health, category breakdown, 12-month spend chart, recent additions and upcoming expiries.
- **Assets** — full CRUD, image upload, category/brand/model/serial, purchase and current value, condition, seller, location, notes, search, filters and sorting.
- **Asset detail** — ownership summary plus five tabs: Overview, History, Warranty, Maintenance and Documents.
- **Timeline** — dated events (purchase, registration, maintenance, repair, warranty, value update, transfer, sale, custom) with costs and notes.
- **Warranties** — per-asset cover plus a global list with active / expiring (30 days) / expired status and countdowns.
- **Maintenance** — service log across all assets with provider, description and cost; adding a record automatically writes a timeline event.
- **Documents** — upload receipts, invoices and warranty cards (PDF/JPG/PNG/WEBP, 15 MB each) and download or delete them later.
- **Backup & restore** — CSV export for spreadsheets, complete JSON backup (including images and documents as base64) and validated restore.
- **Interface** — responsive sidebar, mobile drawer, global search, light/dark themes with persistence, toasts, skeleton/empty states and confirmation dialogs.

All features work offline. No paid APIs, no analytics, no telemetry.

---

## Quick start (Windows 11)

> The project folder already contains a working virtual environment, installed frontend dependencies and a small demo archive.

1. Double-click **`start.bat`**.
2. Two terminal windows open (API and web). Your browser opens at **http://localhost:5173**.
3. To stop the app, close both terminal windows.

If you move the project to another machine, or delete `node_modules` / `.venv`, run **`setup.bat`** once first, then `start.bat`.

### Manual start

Backend (terminal 1):

```bat
cd backend
.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8010
```

Frontend (terminal 2):

```bat
cd frontend
npm run dev
```

Open <http://localhost:5173>. Interactive API docs: <http://127.0.0.1:8010/docs>.

---

## Why port 8010?

Port 8000 is commonly occupied on this machine (an unrelated LogWatch service). Everkeep's API therefore runs on **8010**, and Vite proxies `/api` and `/uploads` to it. Keep both ports free:

- Frontend: `5173`
- Backend: `8010`

---

## Setup from scratch

Requirements: **Python 3.11+** and **Node.js 20+** (tested with Python 3.12 and Node.js 26).

```bat
setup.bat
```

The script:

1. Creates `backend\.venv`.
2. Installs backend dependencies. On locked-down Windows machines, SQLAlchemy is installed from its pure-Python source because compiled wheels may be blocked by Application Control.
3. Installs frontend dependencies and runs a production build check.
4. Seeds the demo archive only when `backend\data\everkeep.db` does not exist yet.

Manual equivalent:

```bat
python -m venv backend\.venv
backend\.venv\Scripts\python.exe -m pip install --upgrade pip
backend\.venv\Scripts\python.exe -m pip install --no-binary sqlalchemy -r backend\requirements.txt
cd frontend
npm install
npm run build
```

---

## Demo data

The included database contains six sample assets (laptop, camera, headphones, furniture, motorcycle, ring) with timelines, warranties and maintenance records so every screen can be evaluated immediately.

- **Add demo data to an empty database:** `cd backend` then `.venv\Scripts\python.exe -m app.seed` (it skips if assets already exist).
- **Start completely fresh:** close the app, delete `backend\data\everkeep.db`, then restart the backend. Categories are re-created automatically.
- Uploaded files live in `backend\uploads\images` and `backend\uploads\documents`.

> Restoring a backup replaces the current archive. Export a fresh backup before testing restore.

---

## Project structure

```
Everkeep Saas Project/
├─ start.bat                 # launch API + web and open the browser
├─ setup.bat                 # first-time dependency setup
├─ README.md
├─ PROJECT_STATUS.md         # build status, verification and decisions
├─ backend/
│  ├─ app/
│  │  ├─ main.py             # FastAPI app, CORS, static uploads, startup seeding
│  │  ├─ database.py         # SQLite engine, session, upload directories
│  │  ├─ models.py           # Asset, Category, Event, Warranty, Maintenance, Document
│  │  ├─ schemas.py          # Pydantic request/response models
│  │  ├─ files.py            # upload validation and file helpers
│  │  ├─ seed.py             # optional demo data
│  │  └─ routers/            # assets, documents, records, backup, dashboard, categories
│  ├─ data/everkeep.db       # SQLite database
│  ├─ uploads/               # local images and documents
│  └─ requirements.txt
└─ frontend/
   ├─ src/
   │  ├─ components/         # Layout, UI primitives, toasts, asset form
   │  ├─ lib/                # typed API client, types, formatters
   │  └─ pages/              # Dashboard, Assets, AssetDetail, Warranties,
   │                         # Maintenance, Documents, Backup, NotFound
   ├─ vite.config.ts         # Tailwind plugin and API proxy
   └─ package.json
```

---

## Data model

| Entity | Purpose |
| --- | --- |
| `Category` | Ten default categories with colour and icon; custom categories supported |
| `Asset` | Core record: identity, purchase, valuation, condition, location, notes, image |
| `AssetEvent` | Timeline entry linked to an asset, with type, date, cost and notes |
| `Warranty` | One cover period per asset with provider, dates and notes |
| `MaintenanceRecord` | Service/repair entry; creation also adds a timeline event |
| `Document` | Uploaded file metadata linked to an asset; bytes stored on disk |

Warranty status is derived from the expiry date at read time: `expired`, `expiring` (30 days or fewer) or `active`.

---

## API overview

Base URL: `http://127.0.0.1:8010`

| Area | Endpoints |
| --- | --- |
| Health | `GET /api/health` |
| Dashboard | `GET /api/dashboard` |
| Categories | `GET/POST /api/categories`, `DELETE /api/categories/{id}` |
| Assets | `GET/POST /api/assets`, `GET/PUT/DELETE /api/assets/{id}` |
| Asset image | `POST/DELETE /api/assets/{id}/image` |
| Timeline | `GET/POST /api/assets/{id}/events`, `PUT/DELETE /api/assets/{id}/events/{eventId}` |
| Per-asset warranty | `GET/PUT/DELETE /api/assets/{id}/warranty` |
| All warranties | `GET /api/warranties?status=active\|expiring\|expired` |
| Maintenance | `GET /api/maintenance`, `GET/POST /api/assets/{id}/maintenance`, `DELETE /api/maintenance/{id}` |
| Documents | `GET /api/documents`, `GET/POST /api/assets/{id}/documents`, `GET /api/documents/{id}/download`, `DELETE /api/documents/{id}` |
| Backup | `GET /api/export/csv`, `GET /api/backup/json`, `POST /api/backup/restore` |

Asset search supports `q`, `category_id`, `condition`, `warranty` and `sort` query parameters.

---

## Verification performed

- Backend health, asset CRUD, image upload/removal, filters and search.
- Timeline create/edit/delete; warranty create/edit/delete and global list.
- Maintenance create/delete with automatic timeline event.
- Document upload, download and delete; MIME/size validation.
- CSV export and full JSON export; JSON restore round-trip (assets, categories, events and document bytes).
- Production frontend build (`tsc -b && vite build`).
- Browser QA of every route at desktop width, light and dark themes, global search, modals and confirmation flows; zero console errors.

Full details and remaining notes are in [PROJECT_STATUS.md](PROJECT_STATUS.md).

---

## Security & privacy

- Single-user, local-only application. There is no authentication by design.
- Do not expose ports 5173/8010 to untrusted networks.
- Backups contain private documents and personal data; store them somewhere trusted.
- File uploads are validated by extension, MIME type and size, but this is not a hardened multi-user service.

---

## Troubleshooting

| Problem | Fix |
| --- | --- |
| `npm` is blocked in PowerShell | Use `npm.cmd` or run through `cmd /c`, as the provided scripts do |
| Backend fails on port 8010 | Another process is using it — close it or change the port in `start.bat` and `frontend/vite.config.ts` |
| `Cannot find native binding` during build | The project already aliases Rollup to its WebAssembly build (`@rollup/wasm-node`); reinstall with `npm install` if `node_modules` was copied incompletely |
| Compiled Python wheel blocked by Application Control | Install SQLAlchemy with `--no-binary sqlalchemy`, as `setup.bat` does |
| Browser opens before the API is ready | Refresh after a few seconds; `start.bat` waits for both services |
| Restore rejected | Only JSON files exported by Everkeep (`format: "everkeep-backup"`) are accepted |

---

Everkeep MVP · v1.0 · Local-first by design.
