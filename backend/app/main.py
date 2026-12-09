from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy import select

from .database import Base, SessionLocal, UPLOAD_DIR, engine
from .models import DEFAULT_CATEGORIES, Category
from .routers import assets, backup, categories, dashboard, documents, records

API_VERSION = "1.0.0"


def seed_default_categories() -> None:
    with SessionLocal() as db:
        if db.scalar(select(Category).limit(1)):
            return
        for name, color, icon in DEFAULT_CATEGORIES:
            db.add(Category(name=name, color=color, icon=icon, is_default=True))
        db.commit()


@asynccontextmanager
async def lifespan(_app: FastAPI):
    Base.metadata.create_all(bind=engine)
    seed_default_categories()
    yield


app = FastAPI(
    title="Everkeep API",
    description="Permanent history of everything you own.",
    version=API_VERSION,
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:4173",
        "http://127.0.0.1:4173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="uploads")

app.include_router(categories.router)
app.include_router(assets.router)
app.include_router(documents.router)
app.include_router(records.warranty_router)
app.include_router(records.maintenance_router)
app.include_router(backup.router)
app.include_router(dashboard.router)


@app.get("/api/health")
def health():
    return {"status": "ok", "service": "everkeep-api", "version": API_VERSION}


@app.get("/")
def root():
    return {"name": "Everkeep API", "docs": "/docs", "version": API_VERSION}
