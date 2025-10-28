from .character import Character
from ..player_classes.player_class import PlayerClass
from ..items.equipment import Equipment
from ..items.consumables.consumable import Consumable
from ..items.consumables.scroll import Scroll
from .entity import Entity

class Player(Character):
    def __init__(self, x: int, y: int, char: str, color: str, name: str, player_class: PlayerClass, xp: int = 0, xp_to_next_level: int = 100):
        super().__init__(x, y, char, color, name)
        self.player_class = player_class
        self.xp = xp
        self.xp_to_next_level = xp_to_next_level

    def interact_with(self, entity: Entity):
        pass

    def equip(self, item: Equipment):
        pass

    def unequip(self, slot: str):
        pass

    def use_item(self, item: Consumable):
        pass

    def learn_spell(self, scroll: Scroll):
        pass

    def prepare_spells(self, spells: list['Spell']):
        pass
