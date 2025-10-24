from sqlalchemy.orm import Session
from ..models.garment import Garment

SAMPLE_ITEMS = [
    {"name": "White Tee", "type": "tshirt", "dominant_color": "white", "brand": "Basic", "season": "summer", "formality": "casual", "pattern": "solid"},
    {"name": "Blue Jeans", "type": "jeans", "dominant_color": "blue", "brand": "DenimCo", "season": "all", "formality": "casual", "pattern": "solid"},
    {"name": "Black Blazer", "type": "blazer", "dominant_color": "black", "brand": "Sharp", "season": "spring", "formality": "formal", "pattern": "solid"},
    {"name": "White Sneakers", "type": "sneakers", "dominant_color": "white", "brand": "Kick", "season": "all", "formality": "casual", "pattern": "solid"},
]


def seed_basic_catalog(db: Session) -> int:
    existing = db.query(Garment).filter(Garment.is_catalog == True).count()
    if existing > 0:
        return 0
    cnt = 0
    for item in SAMPLE_ITEMS:
        g = Garment(is_catalog=True, source="catalog", user_id=None, image_url=None, thumb_url=None, **item)
        db.add(g)
        cnt += 1
    db.commit()
    return cnt
