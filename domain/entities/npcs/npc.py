from ..character import Character
from typing import Dict
from ...items.item import Item
from ..player import Player
from random import choice
import config

class NPC(Character):
    def __init__(self, x: int, y: int, char: str, color: str, name: str,
                xp_yield: int = 0, loot_table: Dict[Item, float] = None, ai_strategy=None):
        super().__init__(x, y, char, color, name)
        self.xp_yield = xp_yield
        self.loot_table = loot_table if loot_table is not None else {}
        self.ai_strategy = ai_strategy
        self.movement_counter = 0
        self.speed = 2
        self.detection_radius = 8

    def perform_action(self, player: Player, game_map):
        pass

    def near_player(self, player_pos):
        player_y, player_x = player_pos
        return abs(self.y - player_y) + abs(self.x - player_x) <= self.detection_radius

    def next_move(self, dungeon, player_pos):
        possible_moves = []
        if self.near_player(player_pos):
            player_y, player_x = player_pos
            if self.y > player_y:
                possible_moves.append((self.y - 1, self.x))
            if self.y < player_y:
                possible_moves.append((self.y + 1, self.x))
            if self.x > player_x:
                possible_moves.append((self.y, self.x - 1))
            if self.x < player_x:
                possible_moves.append((self.y, self.x + 1))
        else:
            possible_moves = [(self.y + dy, self.x + dx) for dy, dx in [(-1, 0), (1, 0), (0, -1), (0, 1)]]

        valid_moves = [(y, x) for y, x in possible_moves
                            if 0 <= y < config.DUNGEON_HEIGHT and 0 <= x < config.DUNGEON_WIDTH and dungeon[y][x] == "."]
        return choice(valid_moves) if valid_moves else (self.y, self.x)

    def move(self, dungeon, player_pos):
        self.movement_counter += 1
        if self.movement_counter >= self.speed:
            self.y, self.x = self.next_move(dungeon, player_pos)
            self.movement_counter = 0
