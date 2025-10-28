from abc import ABC
from typing import Dict, Optional
from .item import Item
from ..player_classes.player_class import PlayerClass

class Equipment(Item, ABC):
    def __init__(self, name: str, description: str, weight: float, value: int,
                slot: str, stat_bonuses: Dict[str, int] = None,
                required_level: int = 1, required_class: Optional[PlayerClass] = None):
        super().__init__(name, description, weight, value)
        self.slot = slot
        self.stat_bonuses = stat_bonuses if stat_bonuses is not None else {}
        self.required_level = required_level
        self.required_class = required_class
