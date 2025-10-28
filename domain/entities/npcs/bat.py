from .hostile_npc import HostileNPC
from typing import Dict
from ...items.item import Item

class Bat(HostileNPC):
    def __init__(self, x: int, y: int, name: str = "Bat", xp_yield: int = 8, loot_table: Dict[Item, float] = None, ai_strategy=None):
        super().__init__(x, y, name=name, xp_yield=xp_yield, loot_table=loot_table, ai_strategy=ai_strategy)
        self.char = "b"
        self.hp = 5
        self.max_hp = 5
        self.speed = 1
