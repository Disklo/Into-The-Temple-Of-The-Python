from abc import ABC
from typing import List, Dict

class PlayerClass(ABC):
    def __init__(self, name: str, base_stats: Dict[str, int],
                 allowed_armor_types: List[str], allowed_weapon_types: List[str]):
        self.name = name
        self.base_stats = base_stats
        self.allowed_armor_types = allowed_armor_types
        self.allowed_weapon_types = allowed_weapon_types
