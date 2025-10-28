from .armor import Armor

class Chestplate(Armor):
    def __init__(self, name: str, description: str, weight: float, value: int,
                flat_armor: int, percentage_armor: float, armor_type: str):
        super().__init__(name, description, weight, value, "chestplate", flat_armor, percentage_armor, armor_type)
