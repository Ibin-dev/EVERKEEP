from datetime import date, timedelta

from sqlalchemy import select

from .database import Base, SessionLocal, engine
from .main import seed_default_categories
from .models import Asset, AssetEvent, Category, MaintenanceRecord, Warranty

TODAY = date.today()

DEMO_ASSETS = [
    {
        "name": "MacBook Pro 14\"",
        "category": "Computers",
        "brand": "Apple",
        "model": "MacBook Pro M3 Pro",
        "serial_number": "C02XJ0K2LVDN",
        "purchase_date": TODAY - timedelta(days=280),
        "purchase_price": 199900,
        "current_value": 158000,
        "condition": "Excellent",
        "seller": "Apple Store, Bengaluru",
        "location": "Home Office",
        "description": "Daily driver laptop with 18GB unified memory and 1TB SSD.",
        "warranty": {
            "provider": "AppleCare+",
            "start_date": TODAY - timedelta(days=280),
            "expiry_date": TODAY + timedelta(days=85),
            "notes": "Covers two incidents of accidental damage every 12 months.",
        },
        "maintenance": [
            {
                "date": TODAY - timedelta(days=60),
                "service_provider": "Apple Service Center",
                "description": "Battery health inspection and keyboard cleaning.",
                "cost": 0,
            }
        ],
    },
    {
        "name": "Sony WH-1000XM5",
        "category": "Electronics",
        "brand": "Sony",
        "model": "WH-1000XM5",
        "serial_number": "S01-8842190",
        "purchase_date": TODAY - timedelta(days=400),
        "purchase_price": 34990,
        "current_value": 21500,
        "condition": "Good",
        "seller": "Croma",
        "location": "Living Room",
        "description": "Noise cancelling headphones used for travel and focus work.",
        "warranty": {
            "provider": "Sony India",
            "start_date": TODAY - timedelta(days=400),
            "expiry_date": TODAY + timedelta(days=22),
            "notes": "Standard one year manufacturer warranty.",
        },
        "maintenance": [],
    },
    {
        "name": "Solid Oak Dining Table",
        "category": "Furniture",
        "brand": "Urban Ladder",
        "model": "Terra 6-Seater",
        "serial_number": "",
        "purchase_date": TODAY - timedelta(days=720),
        "purchase_price": 62000,
        "current_value": 48000,
        "condition": "Good",
        "seller": "Urban Ladder",
        "location": "Dining Room",
        "description": "Six seater solid oak table with a natural matte finish.",
        "warranty": None,
        "maintenance": [
            {
                "date": TODAY - timedelta(days=120),
                "service_provider": "Local carpenter",
                "description": "Sanded and refinished the table top.",
                "cost": 3500,
            }
        ],
    },
    {
        "name": "Royal Enfield Classic 350",
        "category": "Vehicles",
        "brand": "Royal Enfield",
        "model": "Classic 350 Halcyon",
        "serial_number": "ME3U3S5C1NK123456",
        "purchase_date": TODAY - timedelta(days=900),
        "purchase_price": 215000,
        "current_value": 168000,
        "condition": "Excellent",
        "seller": "Royal Enfield, Kochi",
        "location": "Garage",
        "description": "Weekend ride, regularly serviced at the authorised workshop.",
        "warranty": {
            "provider": "Royal Enfield",
            "start_date": TODAY - timedelta(days=900),
            "expiry_date": TODAY - timedelta(days=170),
            "notes": "Extended warranty expired.",
        },
        "maintenance": [
            {
                "date": TODAY - timedelta(days=45),
                "service_provider": "Royal Enfield Service",
                "description": "General service, oil change and brake inspection.",
                "cost": 2800,
            }
        ],
    },
    {
        "name": "LG 55\" OLED TV",
        "category": "Electronics",
        "brand": "LG",
        "model": "OLED55C3PSA",
        "serial_number": "LG-OLED-9932",
        "purchase_date": TODAY - timedelta(days=150),
        "purchase_price": 139990,
        "current_value": 118000,
        "condition": "New",
        "seller": "Reliance Digital",
        "location": "Living Room",
        "description": "4K OLED television with Dolby Vision and webOS.",
        "warranty": {
            "provider": "LG India",
            "start_date": TODAY - timedelta(days=150),
            "expiry_date": TODAY + timedelta(days=580),
            "notes": "Panel warranty included.",
        },
        "maintenance": [],
    },
    {
        "name": "Titanium Signet Ring",
        "category": "Jewellery",
        "brand": "Local Atelier",
        "model": "Signet 8mm",
        "serial_number": "TR-2023-014",
        "purchase_date": TODAY - timedelta(days=1100),
        "purchase_price": 18500,
        "current_value": 22000,
        "condition": "Excellent",
        "seller": "The Jewellery Studio",
        "location": "Locker",
        "description": "Brushed titanium signet ring, custom engraved.",
        "warranty": None,
        "maintenance": [],
    },
]


def run() -> None:
    Base.metadata.create_all(bind=engine)
    seed_default_categories()

    with SessionLocal() as db:
        if db.scalar(select(Asset).limit(1)):
            print("Demo data skipped: assets already exist.")
            return

        categories = {category.name: category for category in db.scalars(select(Category))}

        for index, data in enumerate(DEMO_ASSETS):
            warranty_data = data.pop("warranty")
            maintenance_data = data.pop("maintenance")
            category = categories[data.pop("category")]
            asset = Asset(category_id=category.id, **data)
            db.add(asset)
            db.flush()

            db.add(
                AssetEvent(
                    asset_id=asset.id,
                    event_type="purchase",
                    date=asset.purchase_date,
                    title=f"Purchased {asset.name}",
                    description=f"Acquired from {asset.seller}.",
                    cost=asset.purchase_price,
                )
            )
            db.add(
                AssetEvent(
                    asset_id=asset.id,
                    event_type="registration",
                    date=asset.purchase_date + timedelta(days=1),
                    title="Registered in Everkeep",
                    description="Serial number and purchase details archived.",
                )
            )

            if warranty_data:
                db.add(Warranty(asset_id=asset.id, **warranty_data))
                db.add(
                    AssetEvent(
                        asset_id=asset.id,
                        event_type="warranty",
                        date=warranty_data["start_date"],
                        title="Warranty registered",
                        description=f"{warranty_data['provider']} coverage recorded.",
                    )
                )

            for record in maintenance_data:
                db.add(MaintenanceRecord(asset_id=asset.id, **record))
                db.add(
                    AssetEvent(
                        asset_id=asset.id,
                        event_type="maintenance",
                        date=record["date"],
                        title=f"Maintenance by {record['service_provider']}",
                        description=record["description"],
                        cost=record["cost"] or None,
                    )
                )

        db.commit()
        print(f"Seeded {len(DEMO_ASSETS)} demo assets.")


if __name__ == "__main__":
    run()
