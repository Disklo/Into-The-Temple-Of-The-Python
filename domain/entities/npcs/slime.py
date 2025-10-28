from .hostile_npc import HostileNPC
from typing import Dict
from ...items.item import Item

class Slime(HostileNPC):
    def __init__(self, x: int, y: int, name: str = "Slime", xp_yield: int = 5, loot_table: Dict[Item, float] = None, ai_strategy=None):
        super().__init__(x, y, name=name, xp_yield=xp_yield, loot_table=loot_table, ai_strategy=ai_strategy)
        self.char = "s"
        self.hp = 8
        self.max_hp = 8
        self.speed = 4