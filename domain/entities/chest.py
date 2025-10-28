from typing import List
from .entity import Entity
from ..items.item import Item
from .player import Player

class Chest(Entity):
    def __init__(self, x: int, y: int, is_locked: bool = False, is_open: bool = False, inventory: List[Item] = None):
        super().__init__(x, y, char="C", color="yellow", name="Chest", blocks_movement=True)
        self.is_locked = is_locked
        self.is_open = is_open
        self.inventory = inventory if inventory is not None else []

    def interact(self, player: Player):
        pass
