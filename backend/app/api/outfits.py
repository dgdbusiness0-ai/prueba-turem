from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..api.deps import get_current_user, get_db
from ..models.garment import Garment
from ..models.outfit import Outfit
from ..schemas.outfit import OutfitCreate, OutfitOut
from ..core.config import settings

router = APIRouter(prefix="/outfits", tags=["outfits"])


@router.get("/", response_model=list[OutfitOut])
def list_outfits(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return db.query(Outfit).filter(Outfit.user_id == current_user.id).all()


@router.post("/save", response_model=OutfitOut)
def save_outfit(payload: OutfitCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    count = db.query(Outfit).filter(Outfit.user_id == current_user.id).count()
    if not current_user.is_premium and count >= settings.free_max_saved_outfits:
        raise HTTPException(status_code=402, detail="Free tier saved-outfits limit reached")
    outfit = Outfit(user_id=current_user.id, **payload.model_dump())
    db.add(outfit)
    db.commit()
    db.refresh(outfit)
    return outfit


@router.post("/generate", response_model=list[OutfitOut])
def generate_outfits(
    base_garment_id: int,
    use: str = "mixed",  # wardrobe|catalog|mixed
    style: str | None = None,
    occasion: str | None = None,
    n: int = 6,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    base = db.query(Garment).filter(Garment.id == base_garment_id).first()
    if not base:
        raise HTTPException(status_code=404, detail="Base garment not found")

    def pool_query():
        q = db.query(Garment)
        if use == "wardrobe":
            q = q.filter(Garment.user_id == current_user.id, Garment.is_catalog == False)
        elif use == "catalog":
            q = q.filter(Garment.is_catalog == True)
        else:
            q = q.filter((Garment.user_id == current_user.id) | (Garment.is_catalog == True))
        return q

    pool = pool_query().all()

    results: list[OutfitOut] = []
    # Very simple combinatorics: try pairing base with items of different categories
    tops = [g for g in pool if g.type in {"shirt", "tshirt", "blouse", "sweater"}]
    bottoms = [g for g in pool if g.type in {"pants", "jeans", "skirt", "shorts"}]
    layers = [g for g in pool if g.type in {"jacket", "coat", "blazer", "cardigan"}]
    shoes = [g for g in pool if g.type in {"sneakers", "boots", "heels", "loafers"}]

    def take_first(lst: list[Garment] | None) -> int | None:
        return lst[0].id if lst else None

    for i in range(n):
        outfit = Outfit(
            user_id=current_user.id,
            top_id=base.id if base.type in {"shirt", "tshirt", "blouse", "sweater"} else take_first(tops),
            bottom_id=base.id if base.type in {"pants", "jeans", "skirt", "shorts"} else take_first(bottoms),
            layers_id=take_first(layers),
            shoes_id=take_first(shoes),
            style=style,
            occasion=occasion,
        )
        results.append(OutfitOut.model_validate(outfit))

    return results
