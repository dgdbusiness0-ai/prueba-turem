from typing import List, Optional, Tuple
from ..models.garment import Garment

TOP_TYPES = {"shirt", "tshirt", "blouse", "sweater"}
BOTTOM_TYPES = {"pants", "jeans", "skirt", "shorts"}
LAYER_TYPES = {"jacket", "coat", "blazer", "cardigan"}
SHOE_TYPES = {"sneakers", "boots", "heels", "loafers"}


def is_pattern_clash(pattern_a: Optional[str], pattern_b: Optional[str]) -> bool:
    patterns = {pattern_a or "solid", pattern_b or "solid"}
    if "solid" in patterns:
        return False
    # disallow mixing heavy patterns together (striped+plaid or plaid+print etc.)
    return len(patterns - {"solid"}) >= 2


def color_compatible(colors: List[Optional[str]]) -> bool:
    present = [c.lower() for c in colors if c]
    return len(set(present)) <= 3


def volume_balance(top_type: Optional[str], bottom_type: Optional[str]) -> bool:
    bulky_tops = {"puffer", "oversized_hoodie", "sweater"}
    slim_bottoms = {"skinny_jeans", "leggings", "slim_pants"}
    if top_type in bulky_tops and bottom_type and bottom_type not in slim_bottoms:
        return False
    return True


def validate_outfit(top: Optional[Garment], bottom: Optional[Garment], layer: Optional[Garment], shoes: Optional[Garment]) -> bool:
    # Color rule: <= 3 distinct
    if not color_compatible([
        getattr(top, "dominant_color", None),
        getattr(bottom, "dominant_color", None),
        getattr(layer, "dominant_color", None),
        getattr(shoes, "dominant_color", None),
    ]):
        return False

    # Pattern clash: avoid two non-solid bold patterns together
    pairs = [
        (getattr(top, "pattern", None), getattr(bottom, "pattern", None)),
        (getattr(top, "pattern", None), getattr(layer, "pattern", None)),
        (getattr(bottom, "pattern", None), getattr(layer, "pattern", None)),
    ]
    if any(is_pattern_clash(a, b) for a, b in pairs):
        return False

    # Volume balance: bulky top pairs with slim bottom
    if not volume_balance(getattr(top, "type", None), getattr(bottom, "type", None)):
        return False

    return True


def categorize(pool: List[Garment]) -> Tuple[List[Garment], List[Garment], List[Garment], List[Garment]]:
    tops = [g for g in pool if g.type in TOP_TYPES]
    bottoms = [g for g in pool if g.type in BOTTOM_TYPES]
    layers = [g for g in pool if g.type in LAYER_TYPES]
    shoes = [g for g in pool if g.type in SHOE_TYPES]
    return tops, bottoms, layers, shoes
