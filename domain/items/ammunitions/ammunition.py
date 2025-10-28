from abc import ABC
from ..item import Item

class Ammunition(Item, ABC):
    def __init__(self, name: str, description: str, weight: float, value: int, ammo_type: str):
        super().__init__(name, description, weight, value)
        self.ammo_type = ammo_type
