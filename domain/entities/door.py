from .entity import Entity
from .player import Player

class Door(Entity):
    def __init__(self, x: int, y: int, is_locked: bool = False, is_open: bool = False):
        super().__init__(x, y, char="+", color="yellow", name="Door", blocks_movement=True)
        self.is_locked = is_locked
        self.is_open = is_open

    def interact(self, player: Player):
        pass
