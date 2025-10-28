from .hostile_npc import HostileNPC
from typing import Dict
from ...items.item import Item

class Orc(HostileNPC):
    def __init__(self, x: int, y: int, name: str = "Orc", xp_yield: int = 15, loot_table: Dict[Item, float] = None, ai_strategy=None):
        super().__init__(x, y, name=name, xp_yield=xp_yield, loot_table=loot_table, ai_strategy=ai_strategy)
        self.char = "O"
        self.hp = 20
        self.max_hp = 20
        self.speed = 3