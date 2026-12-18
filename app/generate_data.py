
import random
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Property

cities = {
    "Ahmedabad": "Gujarat",
    "Vadodara": "Gujarat",
    "Surat": "Gujarat",
    "Rajkot": "Gujarat",
    "Gandhinagar": "Gujarat",
    "Mumbai": "Maharashtra",
    "Pune": "Maharashtra",
    "Jaipur": "Rajasthan",
    "Delhi": "Delhi",
    "Bengaluru": "Karnataka"
}

property_types = [
    "Apartment", "Villa", "House", "Commercial", "Farmhouse"
]

titles = [
    "Luxury Property", "Modern Apartment",
    "Premium House", "Family Villa",
    "Beautiful Flat", "Residential Property"
]


def generate_properties(total=100000):
    db: Session = SessionLocal()

    try:
        batch_size = 1000

        for start in range(0, total, batch_size):
            records = []

            for _ in range(min(batch_size, total - start)):
                city, state = random.choice(list(cities.items()))

                records.append(
                    Property(
                        title=random.choice(titles),
                        description="Real estate property for sale or rent.",
                        property_type=random.choice(property_types),
                        city=city,
                        state=state,
                        price=random.randint(1500000, 20000000),
                        bedrooms=random.randint(1, 5),
                        bathrooms=random.randint(1, 4),
                        area_sqft=random.randint(500, 5000),
                        status="Available"
                    )
                )

            db.add_all(records)
            db.commit()

            print(f"Inserted {min(start + batch_size, total)} / {total}")

        print("100,000 properties generated successfully!")

    except Exception as error:
        db.rollback()
        print("Error:", error)

    finally:
        db.close()


if __name__ == "__main__":
    generate_properties()
