from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..api.deps import get_current_user, get_db
from ..models.garment import Garment
from ..models.outfit import Outfit
from ..schemas.outfit import OutfitCreate, OutfitOut
from ..core.config import settings
from ..services.rules import TOP_TYPES, BOTTOM_TYPES, LAYER_TYPES, SHOE_TYPES, validate_outfit, categorize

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
    tops, bottoms, layers, shoes = categorize(pool)

    # Anchor the base garment into the appropriate slot
    def base_top():
        return base if base.type in TOP_TYPES else (tops[0] if tops else None)

    def base_bottom():
        return base if base.type in BOTTOM_TYPES else (bottoms[0] if bottoms else None)

    def pick(lst):
        return lst[0] if lst else None

    suggestions: list[OutfitOut] = []
    tries = 0
    # Build up to n valid outfits using simple iteration of pools
    for t in ([base] if base.type in TOP_TYPES else tops):
        for b in ([base] if base.type in BOTTOM_TYPES else bottoms):
            lay = pick(layers)
            sh = pick(shoes)
            if validate_outfit(t, b, lay, sh):
                outfit = Outfit(
                    user_id=current_user.id,
                    top_id=t.id if t else None,
                    bottom_id=b.id if b else None,
                    layers_id=lay.id if lay else None,
                    shoes_id=sh.id if sh else None,
                    style=style,
                    occasion=occasion,
                )
                suggestions.append(OutfitOut.model_validate(outfit))
                if len(suggestions) >= n:
                    return suggestions
            tries += 1
            if tries > 200:  # avoid long loops on tiny pools
                break
        if len(suggestions) >= n or tries > 200:
            break

    # If not enough, return whatever we have (could be empty if pool too small)
    return suggestions
