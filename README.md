# EVERKEEP
### Permanent History of Everything You Own

EVERKEEP is a personal asset management and ownership archive designed to help you keep track of the things you own, what you paid for them, their current estimated value, warranty coverage, maintenance history, and related documents.

It provides a centralized way to maintain a lasting record of your possessions through a clean, organized dashboard.

## Project Preview

### Dashboard
![EVERKEEP Dashboard](screenshots/dashboard.webp)

### Asset Inventory
![Asset Inventory](screenshots/asset-inventory.webp)

### Asset Details
![Asset Details](screenshots/asset-details.webp)

### Warranty Management
![Warranty Management](screenshots/warranty.webp)

### Maintenance Tracking
![Maintenance Tracking](screenshots/maintenance.webp)

### Document Management
![Document Management](screenshots/documents.webp)

### Backup and Restore
![Backup and Restore](screenshots/backup-restore.webp)

## Key Features

- **Asset Management:** Add, edit, organize, and maintain records of personal assets.
- **Ownership Details:** Store purchase prices, current estimated values, brands, models, serial numbers, and purchase dates.
- **Warranty Tracking:** Monitor active, expiring, and expired warranties.
- **Maintenance History:** Record repairs, servicing details, service providers, and expenses.
- **Document Management:** Store receipts, invoices, and warranty documents locally.
- **Asset Timeline:** Maintain a history of important events associated with each asset.
- **Search and Filtering:** Find assets using relevant details and categories.
- **Data Export:** Export asset information in CSV format and create complete JSON backups.
- **Restore Functionality:** Restore an archive using a compatible EVERKEEP JSON backup.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React, TypeScript |
| Frontend tooling | Vite |
| Backend | Python, FastAPI |
| Database | SQLite |
| Styling | CSS |
| Development | OpenCode, VS Code |

## Architecture and Storage Clarification

**EVERKEEP is currently a local-first, single-user application.**

- Asset records are stored in a local SQLite database.
- Uploaded files are stored in local folders on the user's device.
- The application does not currently use cloud storage, user authentication, or a hosted multi-user backend.
- Data remains on the device unless the user exports and transfers a backup.

The GitHub repository contains the application's source code. Publishing the source code does not mean that the application itself is hosted online.

## Getting Started

### Prerequisites

- Windows operating system
- Python 3.10 or later
- Node.js and npm

### Installation

1. Clone or download this repository.
2. Open the project folder.
3. Run `setup.bat` to prepare the project environment.
4. Run `start.bat` to start the application.
5. Open the local frontend address displayed by the startup process in your browser.

The application runs locally on your machine.

## Project Structure

```text
EVERKEEP/
│
├── backend/
│   ├── app/
│   │   ├── routers/
│   │   ├── database.py
│   │   ├── files.py
│   │   ├── main.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   └── seed.py
│   └── requirements.txt
│
├── frontend/
│   ├── public/
│   ├── src/
│   ├── package.json
│   ├── package-lock.json
│   └── vite.config.ts
│
├── screenshots/
│   ├── dashboard.webp
│   ├── asset-inventory.webp
│   ├── asset-details.webp
│   ├── warranty.webp
│   ├── maintenance.webp
│   ├── documents.webp
│   └── backup-restore.webp
│
├── README.md
├── PROJECT_STATUS.md
├── setup.bat
└── start.bat
```

## Current Project Scope

EVERKEEP is an MVP developed to demonstrate personal asset management, ownership history, warranty tracking, maintenance records, and local data backup.

The application has been tested locally, including data persistence and JSON backup restoration.

### Current Limitations

- No cloud synchronization.
- No multi-user accounts or authentication.
- No online deployment.
- Uploaded documents and database records remain stored locally.

### Future Improvements

- Secure cloud backup and synchronization.
- User authentication and account management.
- Multi-device access.
- Automated warranty reminders.
- Enhanced reporting and analytics.

## Acknowledgement

Developed as part of the student project initiative at **Oltrix Education**.

---

**EVERKEEP – Your possessions have a history. Give that history a home.**
