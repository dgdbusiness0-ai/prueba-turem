from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..api.deps import get_current_user, get_db
from ..models.calendar import OutfitEvent
from ..models.outfit import Outfit
from ..schemas.calendar import OutfitEventCreate, OutfitEventOut

router = APIRouter(prefix="/calendar", tags=["calendar"])


@router.get("/", response_model=list[OutfitEventOut])
def list_events(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return db.query(OutfitEvent).filter(OutfitEvent.user_id == current_user.id).all()


@router.post("/schedule", response_model=OutfitEventOut)
def schedule_event(payload: OutfitEventCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    outfit = db.query(Outfit).filter(Outfit.id == payload.outfit_id, Outfit.user_id == current_user.id).first()
    if not outfit:
        raise HTTPException(status_code=404, detail="Outfit not found")
    evt = OutfitEvent(user_id=current_user.id, outfit_id=payload.outfit_id, date=payload.date, status=payload.status)
    db.add(evt)
    db.commit()
    db.refresh(evt)
    return evt


@router.post("/mark-worn/{event_id}", response_model=OutfitEventOut)
def mark_worn(event_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    evt = db.query(OutfitEvent).filter(OutfitEvent.id == event_id, OutfitEvent.user_id == current_user.id).first()
    if not evt:
        raise HTTPException(status_code=404, detail="Event not found")
    evt.status = "worn"
    db.add(evt)
    db.commit()
    db.refresh(evt)
    return evt
