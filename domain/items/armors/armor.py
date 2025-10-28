from abc import ABC
from ..equipment import Equipment

class Armor(Equipment, ABC):
    def __init__(self, name: str, description: str, weight: float, value: int,
                slot: str, flat_armor: int, percentage_armor: float, armor_type: str):
        super().__init__(name, description, weight, value, slot)
        self.flat_armor = flat_armor
        self.percentage_armor = percentage_armor
        self.armor_type = armor_type
