from .player_class import PlayerClass

class Ranger(PlayerClass):
    def __init__(self):
        super().__init__(
            name="Ranger",
            base_stats={"hp": 80, "mp": 20},
            allowed_armor_types=["light", "medium"],
            allowed_weapon_types=["Bow", "Crossbow", "Dagger"]
        )
