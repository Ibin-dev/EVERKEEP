from __future__ import annotations

from datetime import date as Date, datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

Condition = Literal["New", "Excellent", "Good", "Fair", "Poor"]
EventType = Literal[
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


class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)


# ---------- Categories ----------
class CategoryCreate(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    color: str = Field(default="#5b7cfa", max_length=20)
    icon: str = Field(default="Package", max_length=40)


class CategoryOut(ORMModel):
    id: int
    name: str
    color: str
    icon: str
    is_default: bool


# ---------- Warranty ----------
class WarrantyIn(BaseModel):
    provider: str = Field(min_length=1, max_length=160)
    start_date: Date | None = None
    expiry_date: Date
    notes: str | None = ""

    @field_validator("expiry_date")
    @classmethod
    def expiry_after_start(cls, value, info):
        start = info.data.get("start_date")
        if start and value < start:
            raise ValueError("Expiry date cannot be before the start date")
        return value


class WarrantyOut(ORMModel):
    id: int
    asset_id: int
    provider: str
    start_date: Date | None
    expiry_date: Date
    notes: str | None
    status: str
    days_left: int
    updated_at: datetime


# ---------- Assets ----------
class AssetBase(BaseModel):
    name: str = Field(min_length=1, max_length=160)
    category_id: int
    brand: str | None = ""
    model: str | None = ""
    serial_number: str | None = ""
    purchase_date: Date | None = None
    purchase_price: float = Field(default=0, ge=0)
    current_value: float | None = Field(default=None, ge=0)
    condition: Condition = "Good"
    seller: str | None = ""
    location: str | None = ""
    description: str | None = ""


class AssetCreate(AssetBase):
    pass


class AssetUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=160)
    category_id: int | None = None
    brand: str | None = None
    model: str | None = None
    serial_number: str | None = None
    purchase_date: Date | None = None
    purchase_price: float | None = Field(default=None, ge=0)
    current_value: float | None = Field(default=None, ge=0)
    condition: Condition | None = None
    seller: str | None = None
    location: str | None = None
    description: str | None = None


class AssetOut(ORMModel):
    id: int
    name: str
    category_id: int
    brand: str | None
    model: str | None
    serial_number: str | None
    purchase_date: Date | None
    purchase_price: float
    current_value: float | None
    condition: str
    seller: str | None
    location: str | None
    description: str | None
    image_path: str | None
    image_url: str | None
    created_at: datetime
    updated_at: datetime
    category: CategoryOut
    warranty: WarrantyOut | None
    events_count: int
    maintenance_count: int
    documents_count: int


# ---------- Events ----------
class EventIn(BaseModel):
    event_type: EventType = "custom"
    date: Date
    title: str = Field(min_length=1, max_length=200)
    description: str | None = ""
    cost: float | None = Field(default=None, ge=0)


class EventUpdate(BaseModel):
    event_type: EventType | None = None
    date: Date | None = None
    title: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = None
    cost: float | None = Field(default=None, ge=0)


class EventOut(ORMModel):
    id: int
    asset_id: int
    event_type: str
    date: Date
    title: str
    description: str | None
    cost: float | None
    created_at: datetime
    asset_name: str | None = None


# ---------- Maintenance ----------
class MaintenanceIn(BaseModel):
    date: Date
    service_provider: str | None = Field(default="", max_length=160)
    description: str | None = ""
    cost: float = Field(default=0, ge=0)


class MaintenanceOut(ORMModel):
    id: int
    asset_id: int
    date: Date
    service_provider: str | None
    description: str | None
    cost: float
    created_at: datetime
    asset_name: str | None = None


# ---------- Documents ----------
class DocumentOut(ORMModel):
    id: int
    asset_id: int
    filename: str
    stored_name: str
    mime_type: str
    size: int
    uploaded_at: datetime
    url: str
    asset_name: str | None = None


# ---------- Global lists ----------
class WarrantyWithAssetOut(WarrantyOut):
    asset_name: str
    asset_id: int
    image_url: str | None = None
    category_name: str | None = None


# ---------- Dashboard ----------
class CategorySlice(BaseModel):
    name: str
    count: int
    value: float
    color: str


class DashboardOut(BaseModel):
    total_assets: int
    total_purchase_value: float
    total_current_value: float
    active_warranties: int
    expiring_warranties: int
    expired_warranties: int
    maintenance_spend: float
    recent_assets: list[AssetOut]
    upcoming_warranties: list[WarrantyWithAssetOut]
    category_distribution: list[CategorySlice]
    recent_events: list[EventOut]
