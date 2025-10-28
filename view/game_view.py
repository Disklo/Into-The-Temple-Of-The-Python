import curses
import textwrap
import math

def draw_layout(screen, dungeon, player_pos, section2_text, section3_text, player, in_combat=False, combat_enemy=None):
    if not hasattr(draw_layout, 'colors_initialized'):
        curses.start_color()
        curses.init_pair(1, curses.COLOR_CYAN, curses.COLOR_BLACK)
        draw_layout.colors_initialized = True

    # Player information on the right side panel
    player_info = f"Name: {player.name}\nClass: {player.player_class.name}\nHealth: {player.hp}\n"
    uses_ranged = any(w_type in player.player_class.allowed_weapon_types for w_type in ["Bow", "Crossbow"])
    player_info += "Weapon: Bow" if uses_ranged else "Weapon: Sword & Shield"
    section3_text = player_info

    player_y, player_x = player_pos

    # Visibility map and visual memory of the dungeon
    if not hasattr(draw_layout, 'visibility_map'):
        draw_layout.visibility_map = [[False for _ in range(len(dungeon[0]))] for _ in range(len(dungeon))]
    if not hasattr(draw_layout, 'last_seen_map'):
        draw_layout.last_seen_map = [[None for _ in range(len(dungeon[0]))] for _ in range(len(dungeon))]

    screen.clear()

    # Size of the visible dungeon window
    view_width = 70
    view_height = 16

    # Calculate the top-left corner of the player's view
    top = max(0, min(player_y - view_height // 2, len(dungeon) - view_height))
    left = max(0, min(player_x - view_width // 2, len(dungeon[0]) - view_width))

    # Define the screen divisions
    height, width = screen.getmaxyx()
    vertical_divider = (width // 2) + 25
    horizontal_divider = (height // 2) + 6

    # Helper function to display wrapped text
    def display_formatted_text(start_y, start_x, max_width, max_height, text):
        wrapped_lines = textwrap.wrap(text, max_width)
        for i, line in enumerate(wrapped_lines[:max_height]):
            screen.addstr(start_y + i, start_x, line)

    # Determines if a position is visible to the player (using line of sight)
    def is_visible(y, x):
        distance = math.sqrt((y - player_y) ** 2 + (x - player_x) ** 2)
        if distance > 12:
            return False
        line = bresenham_line(player_y, player_x, y, x)
        for (ly, lx) in line:
            if dungeon[ly][lx] == '#':
                return (ly == y and lx == x)
        return True

    # Bresenham's algorithm to trace lines between two points for LOS
    def bresenham_line(y0, x0, y1, x1):
        line = []
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        error = dx + dy
        while True:
            line.append((y0, x0))
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * error
            if e2 >= dy:
                error += dy
                x0 += sx
            if e2 <= dx:
                error += dx
                y0 += sy
        return line

    # Update visibility and last seen maps
    if not in_combat:
        for y in range(len(dungeon)):
            for x in range(len(dungeon[0])):
                if is_visible(y, x):
                    draw_layout.visibility_map[y][x] = True
                    draw_layout.last_seen_map[y][x] = dungeon[y][x]

    # Draw the dungeon view based on the player's position
    for y in range(view_height):
        for x in range(view_width):
            tile_y = top + y
            tile_x = left + x
            if 0 <= tile_y < len(dungeon) and 0 <= tile_x < len(dungeon[0]):
                if in_combat:
                    if tile_y == combat_enemy.y and tile_x == combat_enemy.x:
                        screen.addch(y + 1, x + 1, dungeon[tile_y][tile_x])
                    elif tile_y == player_y and tile_x == player_x:
                        screen.addch(y + 1, x + 1, "@")
                    else:
                        screen.addch(y + 1, x + 1, ' ')
                else:
                    if draw_layout.visibility_map[tile_y][tile_x]:
                        if is_visible(tile_y, tile_x):
                            tile = dungeon[tile_y][tile_x]
                            screen.addch(y + 1, x + 1, tile)
                        else:
                            tile = draw_layout.last_seen_map[tile_y][tile_x]
                            if tile:
                                screen.addch(y + 1, x + 1, tile, curses.color_pair(1))
                    else:
                        screen.addch(y + 1, x + 1, ' ')

    # Display the texts of the side and footer sections
    display_formatted_text(horizontal_divider + 1, 1, vertical_divider - 2, height - horizontal_divider - 2, section2_text)
    display_formatted_text(1, vertical_divider + 2, width - vertical_divider - 4, height - 2, section3_text)

    # Draw the visual divisions on the interface
    for y in range(height):
        screen.addch(y, vertical_divider, '|')
    for x in range(vertical_divider):
        screen.addch(horizontal_divider, x, '-')

    # Update the screen with all the changes
    screen.refresh()
