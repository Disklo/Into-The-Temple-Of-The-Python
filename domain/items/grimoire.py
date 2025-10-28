from .equipment import Equipment

class Grimoire(Equipment):
    def __init__(self, name: str, description: str, weight: float, value: int,
                spell_capacity: int, prepared_spell_limit: int):
        super().__init__(name, description, weight, value, slot="off_hand")
        self.spell_capacity = spell_capacity
        self.prepared_spell_limit = prepared_spell_limit
