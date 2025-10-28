# domain/items/weapons/weapon.py
from abc import ABC
from ..equipment import Equipment

class Weapon(Equipment, ABC):
    def __init__(self, name: str, description: str, weight: float, value: int,
                slot: str, damage: int, damage_type: str):
        super().__init__(name, description, weight, value, slot)
        self.damage = damage
        self.damage_type = damage_type
