from typing import Optional
from .consumable import Consumable
from ...spell import Spell

class Scroll(Consumable):
    def __init__(self, name: str, description: str, weight: float, value: int,
                spell_to_learn: Optional[Spell] = None, effect: Optional[str] = None):
        super().__init__(name, description, weight, value)
        self.spell_to_learn = spell_to_learn
        self.effect = effect
