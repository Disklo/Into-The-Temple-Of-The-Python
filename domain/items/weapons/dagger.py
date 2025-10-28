# domain/items/weapons/dagger.py
from .weapon import Weapon

class Dagger(Weapon):
    def __init__(self, name: str, description: str, weight: float, value: int,
                damage: int, damage_type: str = "piercing"):
        super().__init__(name, description, weight, value, "main_hand", damage, damage_type)
