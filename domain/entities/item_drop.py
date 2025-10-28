from .entity import Entity
from ..items.item import Item

class ItemDrop(Entity):
    def __init__(self, x: int, y: int, item: Item):
        super().__init__(x, y, char="*", color="yellow", name=f"Drop: {item.name}", blocks_movement=False)
        self.item = item
