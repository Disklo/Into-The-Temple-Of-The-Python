from .npc import NPC
from typing import Dict
from ...items.item import Item

class NeutralNPC(NPC):
    def __init__(self, x: int, y: int, name: str, xp_yield: int = 0, loot_table: Dict[Item, float] = None, ai_strategy=None):
        super().__init__(x, y, char="N", color="green", name=name, xp_yield=xp_yield, loot_table=loot_table, ai_strategy=ai_strategy)
