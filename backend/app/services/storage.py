import os
from typing import Tuple
from ..core.config import settings


def ensure_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def local_save_image(file_bytes: bytes, filename: str) -> Tuple[str, str]:
    ensure_dir(settings.storage_local_path)
    filepath = os.path.join(settings.storage_local_path, filename)
    with open(filepath, "wb") as f:
        f.write(file_bytes)
    # Return web-accessible URL path via StaticFiles mount
    url_path = f"/images/{filename}"
    return url_path, url_path
