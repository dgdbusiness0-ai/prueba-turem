from io import BytesIO
from PIL import Image

try:
    # Optional dependency; fall back gracefully if unavailable
    from rembg import remove as rembg_remove  # type: ignore
except Exception:  # pragma: no cover - environment-dependent
    rembg_remove = None


def remove_background(image_bytes: bytes) -> bytes:
    if rembg_remove is None:
        # Return original bytes if background removal is not available
        return image_bytes
    return rembg_remove(image_bytes)


def resize_image(image_bytes: bytes, max_size: int = 1024) -> bytes:
    with Image.open(BytesIO(image_bytes)) as img:
        img.thumbnail((max_size, max_size))
        buf = BytesIO()
        img.save(buf, format="PNG")
        return buf.getvalue()
