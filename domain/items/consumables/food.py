from .consumable import Consumable

class Food(Consumable):
    def __init__(self, name: str, description: str, weight: float, value: int,
                restores_hp: int, restores_mp: int):
        super().__init__(name, description, weight, value)
        self.restores_hp = restores_hp
        self.restores_mp = restores_mp
