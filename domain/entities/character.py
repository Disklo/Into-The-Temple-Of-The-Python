from abc import ABC
from typing import List, Dict
from .entity import Entity
from ..items.item import Item
from ..items.equipment import Equipment


class Character(Entity, ABC):
    def __init__(self, x: int, y: int, char: str, color: str, name: str, blocks_movement: bool = True,
                hp: int = 0, max_hp: int = 0, mp: int = 0, max_mp: int = 0, level: int = 1,
                inventory: List[Item] = None, equipment: Dict[str, Equipment] = None,
                status_effects: List['StatusEffect'] = None, abilities: List['Ability'] = None):
        super().__init__(x, y, char, color, name, blocks_movement)
        self.hp = hp
        self.max_hp = max_hp
        self.mp = mp
        self.max_mp = max_mp
        self.level = level
        self.inventory = inventory if inventory is not None else []
        self.equipment = equipment if equipment is not None else {}
        self.status_effects = status_effects if status_effects is not None else []
        self.abilities = abilities if abilities is not None else []

    def move(self, dx: int, dy: int):
        self.x += dx
        self.y += dy

    def attack(self, target: 'Character'):
        pass

    def take_damage(self, amount: int):
        self.hp -= amount
        if self.hp <= 0:
            self.die()

    def heal(self, amount: int):
        self.hp = min(self.max_hp, self.hp + amount)

    def die(self):
        pass
