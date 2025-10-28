from abc import ABC
from ..item import Item

class Consumable(Item, ABC):
    def __init__(self, name: str, description: str, weight: float, value: int):
        super().__init__(name, description, weight, value)

    def use(self, target: 'Character'):
        pass