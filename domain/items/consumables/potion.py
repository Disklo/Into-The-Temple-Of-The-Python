from .consumable import Consumable

class Potion(Consumable):
    def __init__(self, name: str, description: str, weight: float, value: int,
                effect: str, amount: int):
        super().__init__(name, description, weight, value)
        self.effect = effect
        self.amount = amount
