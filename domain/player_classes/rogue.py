from .player_class import PlayerClass

class Rogue(PlayerClass):
    def __init__(self):
        super().__init__(
            name="Rogue",
            base_stats={"hp": 70, "mp": 30},
            allowed_armor_types=["light"],
            allowed_weapon_types=["Dagger", "Short Sword", "Crossbow"]
        )
