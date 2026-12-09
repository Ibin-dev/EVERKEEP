# EVERKEEP — Project Status

**Status:** MVP complete and verified  
**Last updated:** 9 December 2026  
**Version:** 1.0.0

---

## 1. Summary

Everkeep is a local-first personal asset archive built with a React/TypeScript frontend and a FastAPI/SQLite backend. All P0 and P1 scope is implemented, the production build passes, and every page has been exercised in a browser with no console errors.

- Budget: ₹0 — free and open-source tooling only.
- No accounts, cloud services, paid APIs, AI services or telemetry.
- Data lives in `backend/data/everkeep.db` and `backend/uploads/`.
- A six-asset demo archive is included for immediate evaluation.

---

## 2. Feature status

### P0 — complete

| Feature | Status | Notes |
| --- | --- | --- |
| Application startup | ✅ | `start.bat`, setup script and manual commands documented |
| Database creation & seeding | ✅ | SQLite created on startup; ten categories seeded |
| Asset CRUD | ✅ | Create, read, update, delete with validation |
| Asset images | ✅ | Upload/replace/remove; served from `/uploads` |
| Dashboard | ✅ | Value totals, warranty stats, category pie, 12-month spend, recents, expiries |
| Asset detail | ✅ | Overview, history, warranty, maintenance and documents tabs |
| Timeline | ✅ | Create, edit, delete; typed events with dates, cost and notes |
| Search | ✅ | Header search + asset page filtering and sorting |
| Responsive premium UI | ✅ | Sidebar/drawer, sticky header, light/dark themes, toasts, empty states, dialogs |

### P1 — complete

| Feature | Status | Notes |
| --- | --- | --- |
| Warranty tracking | ✅ | Per-asset cover, global list, active/expiring/expired states |
| Maintenance log | ✅ | Global and per-asset views; automatic timeline entry |
| Document uploads | ✅ | PDF/JPG/PNG/WEBP, 15 MB limit, download and delete |
| CSV export | ✅ | One row per asset with purchase and warranty fields |
| JSON backup & restore | ✅ | Full archive incl. base64 images/documents; validated restore |
| Theme switching | ✅ | Persisted in `localStorage`, respects OS preference initially |

No placeholder pages or unfinished controls remain.

---

## 3. Verification evidence

### Backend

- `GET /api/health` → `{"status":"ok","service":"everkeep-api","version":"1.0.0"}`
- Asset create/read/update/delete, image upload and removal.
- Filters (`q`, `category_id`, `condition`, `warranty`) and sorting.
- Timeline create/update/delete.
- Warranty upsert/delete plus all-warranty listing and status filtering.
- Maintenance create/delete; timeline event generated automatically.
- Document upload, list, download, delete; rejection of unsupported types.
- CSV export verified (17 columns, correct quoting and calculated warranty status).
- JSON export verified: 7 assets, 10 categories, 24 events, document payload decoded back to the original 70-byte file.
- JSON restore verified end-to-end: `{"message":"Backup restored successfully.","assets":7,"categories":10,"events":24,"documents":1}` and counts confirmed afterwards.

### Frontend

- `npm run build` (`tsc -b && vite build`) passes with code-split bundles.
- Browser QA across `/`, `/assets`, `/assets/:id`, `/warranties`, `/maintenance`, `/documents`, `/backup` and the 404 route.
- Zero console errors on every route.
- Tested create-asset modal, edit asset/value update, timeline entry creation, warranty creation, maintenance creation, document upload, global search, theme persistence and the 404 page.
- Header search `Sony` navigated to `/assets?q=Sony` and returned the matching asset.

### Environment quirks handled

- Port 8000 is occupied by an unrelated service → API runs on **8010**; Vite proxies `/api` and `/uploads`.
- Windows Application Control blocks compiled wheels and native bundler binaries:
  - SQLAlchemy installed with `--no-binary sqlalchemy`.
  - Vite downgraded to v7 (esbuild-based) and Rollup aliased to `@rollup/wasm-node`.
- PowerShell blocks `npm.ps1`; scripts use `npm` through `cmd`/batch.
- The optional native linter (oxlint) is blocked by Application Control, so it was removed; TypeScript's strict build (`tsc -b`) enforces unused-code and type checks.

---

## 4. Architecture

```
React 19 + TypeScript + Vite 7 + Tailwind v4
        │  fetch (typed client)
        ▼
FastAPI + SQLAlchemy 2 + Pydantic 2
        │
        ├─ SQLite  backend/data/everkeep.db
        └─ Files   backend/uploads/{images,documents}
```

- Frontend routes are client-side via React Router.
- Vite dev server proxies `/api` and `/uploads` to `127.0.0.1:8010`.
- Warranty status is computed from expiry dates on read; nothing depends on a background job.
- Backup restore validates the payload, replaces data transactionally and rewrites uploaded files.

---

## 5. Data & backup notes

- Demo archive: six assets with timelines, warranties and maintenance records.
- Optional reseed: `cd backend && .venv\Scripts\python.exe -m app.seed` (skips when assets exist).
- Full reset: stop the app, delete `backend/data/everkeep.db`, restart.
- **Restore is destructive:** it replaces all current assets and documents. The UI asks for confirmation and the API validates the file first.

---

## 6. Known limitations (intentional for MVP)

- Single-user local app with no authentication or multi-user access control.
- SQLite and local disk only; no sync or remote storage.
- Document uploads rely on extension + MIME + size checks, not virus scanning.
- Backup restore is all-or-nothing rather than a merge.
- Dev workflow runs two processes (API and Vite); no single-binary packaging yet.
- Demo assets have no photos or attached files; upload your own to exercise the image and document views.

---

## 7. Possible next steps

1. Optional single-command production mode (serve `frontend/dist` from FastAPI).
2. Export/import individual assets rather than whole-archive restore.
3. Attachments on timeline events, not only assets.
4. Recurring maintenance reminders and depreciation projections.
5. Automated tests (pytest + Playwright) for regression safety.
6. Encrypted or password-protected backups.

---

## 8. Handover checklist

- [x] Backend implemented and manually tested
- [x] Frontend pages and flows implemented
- [x] Production build passes
- [x] Browser QA complete, no console errors
- [x] Demo data available
- [x] Backup/restore round-trip verified
- [x] `README.md` with setup, run and troubleshooting
- [x] `setup.bat` and `start.bat` provided
- [x] Test artifacts removed from the project root
