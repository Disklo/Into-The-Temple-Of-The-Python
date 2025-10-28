# domain/items/weapons/staff.py
from .weapon import Weapon

class Staff(Weapon):
    def __init__(self, name: str, description: str, weight: float, value: int,
                damage: int, damage_type: str = "bludgeoning"):
        super().__init__(name, description, weight, value, "main_hand", damage, damage_type)
