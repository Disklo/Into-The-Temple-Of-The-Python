from .player_class import PlayerClass

class Knight(PlayerClass):
    def __init__(self):
        super().__init__(
            name="Knight",
            base_stats={"hp": 100, "mp": 10},
            allowed_armor_types=["light", "medium", "heavy"],
            allowed_weapon_types=["Sword", "Short Sword"]
        )
