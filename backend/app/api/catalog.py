from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..api.deps import get_current_user, get_db
from ..models.garment import Garment
from ..schemas.garment import GarmentOut

router = APIRouter(prefix="/catalog", tags=["catalog"])


@router.get("/", response_model=list[GarmentOut])
def list_catalog(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    items = db.query(Garment).filter(Garment.is_catalog == True).all()
    return items
