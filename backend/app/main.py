from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from .core.config import settings
from .db.session import engine
from .db.base import Base
from .models import *  # noqa: F401,F403 ensure model registry is loaded
from .api import auth, wardrobe, catalog, outfits, assistant, subscriptions, calendar, payments

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(auth.router)
app.include_router(wardrobe.router)
app.include_router(catalog.router)
app.include_router(outfits.router)
app.include_router(assistant.router)
app.include_router(subscriptions.router)
app.include_router(calendar.router)
app.include_router(payments.router)

# Static serving for locally saved images
app.mount("/images", StaticFiles(directory=settings.storage_local_path), name="images")
