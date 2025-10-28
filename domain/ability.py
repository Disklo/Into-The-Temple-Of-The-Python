from abc import ABC
from typing import Optional


class Ability(ABC):
    def __init__(self, name: str, description: str, mp_cost: int, cooldown: int,
                current_cooldown: int, current_level: int, max_level: int, user_min_level: int):
        self.name = name
        self.description = description
        self.mp_cost = mp_cost
        self.cooldown = cooldown
        self.current_cooldown = current_cooldown
        self.current_level = current_level
        self.max_level = max_level
        self.user_min_level = user_min_level

    def use(self, user: 'Character', target: Optional['Character']):
        pass
