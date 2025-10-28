from random import choice
import config

def random_empty_position(dungeon):
    positions = [(row, col) for row in range(config.DUNGEON_HEIGHT)
                for col in range(config.DUNGEON_WIDTH) if dungeon[row][col] == "."]
    return choice(positions)

def enemy_pos_far_from_player(dungeon, player_pos):
    player_y, player_x = player_pos
    positions = [(row, col) for row in range(config.DUNGEON_HEIGHT) for col in range(config.DUNGEON_WIDTH)
                if dungeon[row][col] == "." and abs(row - player_y) > 10 and abs(col - player_x) > 10]
    return choice(positions) if positions else random_empty_position(dungeon)

def item_pos_far_from_player(dungeon, player_pos):
    player_y, player_x = player_pos
    positions = [(row, col) for row in range(config.DUNGEON_HEIGHT) for col in range(config.DUNGEON_WIDTH)
                if dungeon[row][col] == "." and abs(row - player_y) > 20 and abs(col - player_x) > 20]
    return choice(positions) if positions else random_empty_position(dungeon)

def find_first_enemy_in_direction(player_pos, direction, max_range, enemies, dungeon):
    y, x = player_pos
    dy, dx = 0, 0

    if direction == 'w':
        dy = -1
    elif direction == 's':
        dy = 1
    elif direction == 'a':
        dx = -1
    elif direction == 'd':
        dx = 1

    for i in range(1, max_range + 1):
        new_y, new_x = y + i * dy, x + i * dx

        if not (0 <= new_y < len(dungeon) and 0 <= new_x < len(dungeon[0])):
            return None  # Out of bounds

        if dungeon[new_y][new_x] == '#':
            return None  # Hit a wall

        for enemy in enemies:
            if enemy.y == new_y and enemy.x == new_x:
                return enemy  # Found an enemy

    return None  # No enemy found in range