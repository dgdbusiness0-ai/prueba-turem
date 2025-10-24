from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, Query
from sqlalchemy.orm import Session
from ..api.deps import get_current_user, get_db
from ..models.garment import Garment
from ..schemas.garment import GarmentCreate, GarmentOut
from ..services.image import remove_background, resize_image
from ..services.storage import local_save_image
from ..core.config import settings

router = APIRouter(prefix="/wardrobe", tags=["wardrobe"])


@router.get("/", response_model=list[GarmentOut])
def list_garments(
    type: str | None = Query(None),
    dominant_color: str | None = Query(None),
    season: str | None = Query(None),
    formality: str | None = Query(None),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    q = db.query(Garment).filter((Garment.user_id == current_user.id) | (Garment.is_catalog == True))
    if type:
        q = q.filter(Garment.type == type)
    if dominant_color:
        q = q.filter(Garment.dominant_color == dominant_color)
    if season:
        q = q.filter(Garment.season == season)
    if formality:
        q = q.filter(Garment.formality == formality)
    items = q.all()
    return items


@router.post("/add", response_model=GarmentOut)
def add_garment(payload: GarmentCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    count = db.query(Garment).filter(Garment.user_id == current_user.id, Garment.is_catalog == False).count()
    if not current_user.is_premium and count >= settings.free_max_garments:
        raise HTTPException(status_code=402, detail="Free tier limit reached")
    garment = Garment(user_id=current_user.id, source="wardrobe", is_catalog=False, **payload.model_dump())
    db.add(garment)
    db.commit()
    db.refresh(garment)
    return garment


@router.post("/upload", response_model=GarmentOut)
async def upload_garment(
    name: str,
    type: str,
    dominant_color: str | None = None,
    brand: str | None = None,
    season: str | None = None,
    formality: str | None = None,
    pattern: str | None = None,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    count = db.query(Garment).filter(Garment.user_id == current_user.id, Garment.is_catalog == False).count()
    if not current_user.is_premium and count >= settings.free_max_garments:
        raise HTTPException(status_code=402, detail="Free tier limit reached")

    raw = await file.read()
    processed = remove_background(raw)
    processed = resize_image(processed, 1024)

    path, thumb = local_save_image(processed, file.filename)

    garment = Garment(
        user_id=current_user.id,
        source="wardrobe",
        name=name,
        type=type,
        dominant_color=dominant_color,
        brand=brand,
        season=season,
        formality=formality,
        pattern=pattern,
        image_url=path,
        thumb_url=thumb,
        is_catalog=False,
    )
    db.add(garment)
    db.commit()
    db.refresh(garment)
    return garment
