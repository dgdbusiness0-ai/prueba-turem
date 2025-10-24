from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..api.deps import get_current_user, get_db

router = APIRouter(prefix="/payments", tags=["payments"])


@router.post("/create-checkout-session")
def create_checkout_session(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    # Stubbed for MVP: return fake session id
    return {"session_id": "stub_session"}


@router.post("/webhook")
def webhook():
    # Stubbed webhook endpoint
    return {"received": True}
