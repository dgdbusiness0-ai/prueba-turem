import sys
from sqlalchemy.orm import Session
from backend.app.db.session import SessionLocal
from backend.app.services.catalog_seed import seed_basic_catalog


def main():
    db: Session = SessionLocal()
    try:
        n = seed_basic_catalog(db)
        print(f"Seeded {n} catalog items")
    finally:
        db.close()


if __name__ == "__main__":
    sys.exit(main())
