# domain/items/weapons/sword.py
from .weapon import Weapon

class Sword(Weapon):
    def __init__(self, name: str, description: str, weight: float, value: int,
                damage: int, damage_type: str = "slashing"):
        super().__init__(name, description, weight, value, "main_hand", damage, damage_type)
