from .npc import NPC
from typing import Dict
from ...items.item import Item

class HostileNPC(NPC):
    def __init__(self, x: int, y: int, name: str = "Goblin", xp_yield: int = 10, loot_table: Dict[Item, float] = None, ai_strategy=None):
        super().__init__(x, y, char="H", color="red", name=name, xp_yield=xp_yield, loot_table=loot_table, ai_strategy=ai_strategy)
