from .entity import Entity
from .player import Player

class Bonfire(Entity):
    def __init__(self, x: int, y: int, is_used: bool = False):
        super().__init__(x, y, char="B", color="yellow", name="Bonfire", blocks_movement=False)
        self.is_used = is_used

    def interact(self, player: Player):
        pass
