from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..api.deps import get_current_user, get_db

router = APIRouter(prefix="/subscriptions", tags=["subscriptions"])


@router.get("/status")
def status(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return {"is_premium": current_user.is_premium}
