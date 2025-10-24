from typing import List, Optional
from ..models.garment import Garment

BASIC_COLOR_PALETTES = [
    {"name": "monochrome", "allowed": ["black", "white", "grey"]},
    {"name": "warm", "allowed": ["red", "orange", "yellow", "brown", "beige"]},
    {"name": "cool", "allowed": ["blue", "green", "purple", "navy", "teal"]},
]


def is_pattern_clash(pattern_a: Optional[str], pattern_b: Optional[str]) -> bool:
    patterns = {pattern_a or "solid", pattern_b or "solid"}
    return "print" in patterns and ("plaid" in patterns or "striped" in patterns)


def color_compatible(colors: List[str]) -> bool:
    distinct = [c for c in colors if c]
    return len(set(distinct)) <= 3


def volume_balance(top_type: Optional[str], bottom_type: Optional[str]) -> bool:
    bulky_tops = {"puffer", "oversized_hoodie", "sweater"}
    slim_bottoms = {"skinny_jeans", "leggings", "slim_pants"}
    if top_type in bulky_tops and bottom_type not in slim_bottoms:
        return False
    return True
