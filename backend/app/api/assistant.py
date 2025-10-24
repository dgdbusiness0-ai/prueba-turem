from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..api.deps import get_current_user, get_db
from ..models.garment import Garment
from ..schemas.outfit import OutfitOut

router = APIRouter(prefix="/assistant", tags=["assistant"])


@router.get("/suggest", response_model=list[OutfitOut])
def suggest(style: str | None = None, occasion: str | None = None, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    # MVP: return empty outfits with style/occasion to be filled by generator screen
    return []
