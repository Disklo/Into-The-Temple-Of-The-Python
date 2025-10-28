from .entity import Entity
from .player import Player

class Stairs(Entity):
    def __init__(self, x: int, y: int, leads_down: bool = True):
        super().__init__(x, y, char=">", color="yellow", name="Stairs", blocks_movement=False)
        self.leads_down = leads_down

    def interact(self, player: Player):
        pass
