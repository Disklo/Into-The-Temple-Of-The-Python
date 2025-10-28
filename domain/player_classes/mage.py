from .player_class import PlayerClass

class Mage(PlayerClass):
    def __init__(self):
        super().__init__(
            name="Mage",
            base_stats={"hp": 60, "mp": 50},
            allowed_armor_types=["cloth"],
            allowed_weapon_types=["Staff"]
        )
