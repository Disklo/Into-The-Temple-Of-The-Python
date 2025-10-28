from .item import Item

class Key(Item):
    def __init__(self, name: str, description: str, weight: float, value: int, key_id: str):
        super().__init__(name, description, weight, value)
        self.key_id = key_id
