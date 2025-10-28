from abc import ABC
from .ability import Ability

class Spell(Ability, ABC):
    def __init__(self, name: str, description: str, mp_cost: int, cooldown: int,
                current_cooldown: int, current_level: int, max_level: int, user_min_level: int,
                spell_type: str, target_type: str):
        super().__init__(name, description, mp_cost, cooldown, current_cooldown, current_level, max_level, user_min_level)
        self.spell_type = spell_type
        self.target_type = target_type
