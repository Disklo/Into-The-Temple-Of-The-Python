import curses
from random import choice
from controller.dungeon_controller import DungeonController
from domain.entities.player import Player
from domain.player_classes.knight import Knight
from domain.player_classes.ranger import Ranger
from domain.entities.npcs.hostile_npc import HostileNPC
from domain.entities.npcs.orc import Orc
from domain.entities.npcs.slime import Slime
from domain.entities.npcs.bat import Bat
from domain.items.equipment import Equipment
from domain.items.weapons.weapon import Weapon
from utils.map_utils import random_empty_position, enemy_pos_far_from_player
from view.menu import menu_screen, choose_class, get_player_name
from view.game_view import draw_layout
import config

def game_loop(stdscr):
    menu_screen(stdscr)
    player_class_name = choose_class(stdscr)
    name = get_player_name(stdscr)

    if player_class_name == "Knight":
        player_class_instance = Knight()
    else:
        player_class_instance = Ranger()

    player = Player(x=0, y=0, char="@", color="white", name=name, player_class=player_class_instance)

    dungeon_controller = DungeonController()
    dungeon = dungeon_controller.generate_dungeon()
    player.y, player.x = random_empty_position(dungeon)

    enemy_types = [HostileNPC, Orc, Slime, Bat]
    npcs = [choice(enemy_types)(x=0, y=0) for _ in range(config.NUM_NPCS)]
    for npc in npcs:
        npc.y, npc.x = enemy_pos_far_from_player(dungeon, (player.y, player.x))

    curses.curs_set(0)
    stdscr.keypad(True)
    stdscr.nodelay(True)

    content2 = ""
    content3 = ""

    # Game state variables
    in_combat = False
    combat_enemy = None
    is_targeting = False
    viewing_inventory = False
    viewing_equipment = False
    selecting_equip_for_slot = None
    
    equipment_slots = ["main_hand", "off_hand", "helmet", "chestplate", "leggings", "boots"]

    while True:
        stdscr.clear()

        for npc in npcs:
            if npc.y == player.y and npc.x == player.x:
                in_combat = True
                combat_enemy = npc
                break
        else:
            in_combat = False

        visual_dungeon = [list(row) for row in dungeon]
        for npc in npcs:
            visual_dungeon[npc.y][npc.x] = npc.char
        visual_dungeon[player.y][player.x] = "@"

        # Bottom panel rendering
        if in_combat:
            content2 = "Press F to flee"
        elif is_targeting:
            content2 = "Shoot in which direction? (w, a, s, d) or 0 to cancel"
        elif viewing_inventory:
            inventory_text = "Inventory (0 to go back):\n"
            if not player.inventory:
                inventory_text += "  Empty"
            else:
                for item in player.inventory:
                    inventory_text += f"  - {getattr(item, 'name', 'Unknown Item')} (x{getattr(item, 'quantity', 1)})\n"
            content2 = inventory_text
        elif selecting_equip_for_slot is not None:
            slot_to_manage = selecting_equip_for_slot
            equipment_text = f"Equip to {slot_to_manage} (0 to go back):\n"
            equippable_items = [item for item in player.inventory if isinstance(item, Equipment) and item.slot == slot_to_manage]
            
            current_item = player.equipment.get(slot_to_manage)
            option_idx = 1
            if current_item:
                equipment_text += f"{option_idx}. Unequip - {current_item.name}\n"
                option_idx += 1

            for item in equippable_items:
                equipment_text += f"{option_idx}. {item.name}\n"
                option_idx += 1
            content2 = equipment_text
        elif viewing_equipment:
            equipment_text = "Equipment (0 to go back):\n"
            for i, slot in enumerate(equipment_slots):
                item = player.equipment.get(slot)
                item_name = item.name if item else "empty"
                equipment_text += f"{i + 1}. {slot} - {item_name}\n"
            content2 = equipment_text
        else:
            content2 = "Actions:\n1. Interact\n2. Inventory\n3. Equipment"
            if any(isinstance(item, Weapon) and hasattr(item, 'range') and item.range > 0 for item in player.equipment.values() if item):
                content2 += "\n4. Ranged attack"
            content2 += "\n0. Exit to menu"

        dungeon_str = ["".join(row) for row in visual_dungeon]
        draw_layout(stdscr, dungeon_str, (player.y, player.x), content2, content3, player, in_combat, combat_enemy)

        key = stdscr.getch()
        if key == ord('q'):
            break

        # Input handling
        current_view = 'game'
        if viewing_inventory: current_view = 'inventory'
        if viewing_equipment: current_view = 'equipment'
        if selecting_equip_for_slot: current_view = 'selecting_equip'
        if is_targeting: current_view = 'targeting'
        if in_combat: current_view = 'combat'

        if current_view == 'combat':
            if key == ord('f'):
                combat_enemy.y, combat_enemy.x = enemy_pos_far_from_player(dungeon, (player.y, player.x))
            continue

        if current_view == 'targeting':
            if key in [ord('w'), ord('a'), ord('s'), ord('d')]:
                direction = chr(key)
                message = dungeon_controller.handle_ranged_attack(player, npcs, dungeon, direction)
                is_targeting = False
                draw_layout(stdscr, dungeon_str, (player.y, player.x), message, content3, player, in_combat, combat_enemy)
                stdscr.nodelay(False)
                stdscr.getch()
                stdscr.nodelay(True)
            elif key == ord('0'):
                is_targeting = False
            continue

        if current_view == 'inventory':
            if key == ord('0'): viewing_inventory = False
            continue

        if current_view == 'equipment':
            if key == ord('0'): viewing_equipment = False
            elif ord('1') <= key <= ord(str(len(equipment_slots))):
                selecting_equip_for_slot = equipment_slots[key - ord('1')]
            continue

        if current_view == 'selecting_equip':
            slot_to_manage = selecting_equip_for_slot
            equippable_items = [item for item in player.inventory if isinstance(item, Equipment) and item.slot == slot_to_manage]
            current_item = player.equipment.get(slot_to_manage)

            if key == ord('0'):
                selecting_equip_for_slot = None
            elif ord('1') <= key < ord('1') + 9:
                choice_idx = key - ord('1')
                
                if current_item:
                    if choice_idx == 0: # First option is unequip
                        player.unequip(slot_to_manage)
                        selecting_equip_for_slot = None 
                    else:
                        item_idx_to_equip = choice_idx - 1
                        if 0 <= item_idx_to_equip < len(equippable_items):
                            player.equip(equippable_items[item_idx_to_equip])
                            selecting_equip_for_slot = None 
                else:
                    # No item was equipped, so list starts from 1
                    item_idx_to_equip = choice_idx
                    if 0 <= item_idx_to_equip < len(equippable_items):
                        player.equip(equippable_items[item_idx_to_equip])
                        selecting_equip_for_slot = None 
            continue

        # Input
        if key == ord('2'): viewing_inventory = True
        elif key == ord('3'): viewing_equipment = True
        elif key == ord('4'): is_targeting = True
        
        movement_y, movement_x = 0, 0
        if key == curses.KEY_UP: movement_y = -1
        elif key == curses.KEY_DOWN: movement_y = 1
        elif key == curses.KEY_LEFT: movement_x = -1
        elif key == curses.KEY_RIGHT: movement_x = 1

        if movement_y != 0 or movement_x != 0:
            new_y = player.y + movement_y
            new_x = player.x + movement_x
            if 0 <= new_y < config.DUNGEON_HEIGHT and 0 <= new_x < config.DUNGEON_WIDTH and dungeon[new_y][new_x] == ".":
                player.y, player.x = new_y, new_x

            for npc in npcs:
                if hasattr(npc, 'move'):
                    npc.move(dungeon, (player.y, player.x))

if __name__ == '__main__':
    curses.wrapper(game_loop)