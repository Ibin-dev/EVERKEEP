from datetime import date, datetime

from sqlalchemy import Date, DateTime, Float, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base

DEFAULT_CATEGORIES = [
    ("Electronics", "#5b7cfa", "Cpu"),
    ("Computers", "#8b5cf6", "Laptop"),
    ("Furniture", "#d97706", "Armchair"),
    ("Vehicles", "#0ea5e9", "Car"),
    ("Appliances", "#14b8a6", "WashingMachine"),
    ("Clothing", "#ec4899", "Shirt"),
    ("Jewellery", "#eab308", "Gem"),
    ("Books", "#a855f7", "BookOpen"),
    ("Property", "#10b981", "Building2"),
    ("Other", "#64748b", "Package"),
]

CONDITIONS = ["New", "Excellent", "Good", "Fair", "Poor"]

EVENT_TYPES = [
    "purchase",
    "registration",
    "maintenance",
    "repair",
    "warranty",
    "value",
    "transfer",
    "sale",
    "custom",
]


class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80), unique=True, index=True)
    color: Mapped[str] = mapped_column(String(20), default="#64748b")
    icon: Mapped[str] = mapped_column(String(40), default="Package")
    is_default: Mapped[bool] = mapped_column(default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    assets: Mapped[list["Asset"]] = relationship(back_populates="category")


class Asset(Base):
    __tablename__ = "assets"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(160), index=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))
    brand: Mapped[str | None] = mapped_column(String(120), default="")
    model: Mapped[str | None] = mapped_column(String(120), default="")
    serial_number: Mapped[str | None] = mapped_column(String(120), default="")
    purchase_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    purchase_price: Mapped[float] = mapped_column(Float, default=0)
    current_value: Mapped[float | None] = mapped_column(Float, nullable=True)
    condition: Mapped[str] = mapped_column(String(20), default="Good")
    seller: Mapped[str | None] = mapped_column(String(160), default="")
    location: Mapped[str | None] = mapped_column(String(160), default="")
    description: Mapped[str | None] = mapped_column(Text, default="")
    image_path: Mapped[str | None] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), onupdate=func.now()
    )

    category: Mapped[Category] = relationship(back_populates="assets")
    warranty: Mapped["Warranty | None"] = relationship(
        back_populates="asset", cascade="all, delete-orphan", uselist=False
    )
    events: Mapped[list["AssetEvent"]] = relationship(
        back_populates="asset", cascade="all, delete-orphan"
    )
    maintenance: Mapped[list["MaintenanceRecord"]] = relationship(
        back_populates="asset", cascade="all, delete-orphan"
    )
    documents: Mapped[list["Document"]] = relationship(
        back_populates="asset", cascade="all, delete-orphan"
    )

    @property
    def image_url(self) -> str | None:
        return f"/uploads/{self.image_path}" if self.image_path else None

    @property
    def events_count(self) -> int:
        return len(self.events)

    @property
    def maintenance_count(self) -> int:
        return len(self.maintenance)

    @property
    def documents_count(self) -> int:
        return len(self.documents)


class Warranty(Base):
    __tablename__ = "warranties"

    id: Mapped[int] = mapped_column(primary_key=True)
    asset_id: Mapped[int] = mapped_column(
        ForeignKey("assets.id", ondelete="CASCADE"), unique=True, index=True
    )
    provider: Mapped[str] = mapped_column(String(160))
    start_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    expiry_date: Mapped[date] = mapped_column(Date)
    notes: Mapped[str | None] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), onupdate=func.now()
    )

    asset: Mapped[Asset] = relationship(back_populates="warranty")

    @property
    def status(self) -> str:
        today = date.today()
        if self.expiry_date < today:
            return "expired"
        if (self.expiry_date - today).days <= 30:
            return "expiring"
        return "active"

    @property
    def days_left(self) -> int:
        return (self.expiry_date - date.today()).days


class AssetEvent(Base):
    __tablename__ = "asset_events"

    id: Mapped[int] = mapped_column(primary_key=True)
    asset_id: Mapped[int] = mapped_column(
        ForeignKey("assets.id", ondelete="CASCADE"), index=True
    )
    event_type: Mapped[str] = mapped_column(String(30), default="custom")
    date: Mapped[date] = mapped_column(Date)
    title: Mapped[str] = mapped_column(String(200))
    description: Mapped[str | None] = mapped_column(Text, default="")
    cost: Mapped[float | None] = mapped_column(Float, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    asset: Mapped[Asset] = relationship(back_populates="events")


class MaintenanceRecord(Base):
    __tablename__ = "maintenance_records"

    id: Mapped[int] = mapped_column(primary_key=True)
    asset_id: Mapped[int] = mapped_column(
        ForeignKey("assets.id", ondelete="CASCADE"), index=True
    )
    date: Mapped[date] = mapped_column(Date)
    service_provider: Mapped[str | None] = mapped_column(String(160), default="")
    description: Mapped[str | None] = mapped_column(Text, default="")
    cost: Mapped[float] = mapped_column(Float, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    asset: Mapped[Asset] = relationship(back_populates="maintenance")


class Document(Base):
    __tablename__ = "documents"

    id: Mapped[int] = mapped_column(primary_key=True)
    asset_id: Mapped[int] = mapped_column(
        ForeignKey("assets.id", ondelete="CASCADE"), index=True
    )
    filename: Mapped[str] = mapped_column(String(255))
    stored_name: Mapped[str] = mapped_column(String(255))
    mime_type: Mapped[str] = mapped_column(String(120))
    size: Mapped[int] = mapped_column(Integer)
    uploaded_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    asset: Mapped[Asset] = relationship(back_populates="documents")

    @property
    def url(self) -> str:
        return f"/uploads/documents/{self.stored_name}"
