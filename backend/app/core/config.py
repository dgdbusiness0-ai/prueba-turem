from pydantic_settings import BaseSettings
from pydantic import AnyUrl
from typing import Optional


class Settings(BaseSettings):
    app_name: str = "ClosetBot API"
    environment: str = "development"
    secret_key: str = "change-me-in-prod"
    access_token_expire_minutes: int = 60 * 24 * 7  # 7 days

    # Database
    database_url: str = "sqlite:///./data/app.db"

    # Storage
    storage_backend: str = "local"  # local or s3
    storage_local_path: str = "./storage/images"

    # Freemium limits
    free_max_garments: int = 100
    free_max_saved_outfits: int = 10

    # Stripe (stubs for MVP)
    stripe_public_key: Optional[str] = None
    stripe_secret_key: Optional[str] = None
    stripe_webhook_secret: Optional[str] = None

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()