import random
import config
from utils.map_utils import find_first_enemy_in_direction
class DungeonController:
    def __init__(self):
        self.dungeon = []
        self.rooms = []

    def handle_ranged_attack(self, player, npcs, dungeon, direction):
        weapon = player.equipment.get("main_hand")
        if not weapon or weapon.range <= 0:
            return "You don't have a ranged weapon equipped."

        projectile_type = weapon.projectile_type
        if not projectile_type:
            return "Your weapon doesn't use projectiles."

        projectile_in_inventory = None
        for item in player.inventory:
            if item.name == projectile_type and item.quantity > 0:
                projectile_in_inventory = item
                break

        if not projectile_in_inventory:
            return f"You don't have any {projectile_type}s."

        target = find_first_enemy_in_direction((player.y, player.x), direction, weapon.range, npcs, dungeon)

        if target:
            projectile_in_inventory.quantity -= 1
            target.health -= weapon.damage
            if target.health <= 0:
                npcs.remove(target)
                return f"You hit and defeated the {target.symbol}!"
            else:
                return f"You hit the {target.symbol}, leaving it with {target.health} health."
        else:
            projectile_in_inventory.quantity -= 1
            return "You shot into the void."

    def generate_dungeon(self):
        # Class that represents a rectangular room
        class Room:
            def __init__(self, x, y, width, height):
                self.x = x
                self.y = y
                self.width = width
                self.height = height

            # Returns the center of the room
            def center(self):
                return (self.x + self.width // 2, self.y + self.height // 2)

            # Checks if this room intersects another
            def intersects(self, other):
                return not (
                    self.x + self.width < other.x or
                    self.x > other.x + other.width or
                    self.y + self.height < other.y or
                    self.y > other.y + other.height
                )

        # Class that represents a "leaf node" of the BSP division
        class Leaf:
            MIN_SIZE = 6  # Minimum size a leaf can have before stopping division

            def __init__(self, x, y, width, height):
                self.x = x
                self.y = y
                self.width = width
                self.height = height
                self.left_child = None
                self.right_child = None
                self.room = None

            # Divides the leaf into two child leaves
            def split(self):
                if self.left_child or self.right_child:
                    return False  # Already split

                split_horizontally = random.choice([True, False])

                # Automatically decides the best split direction based on aspect ratio
                if self.width > self.height and self.width / self.height >= 1.25:
                    split_horizontally = False
                elif self.height > self.width and self.height / self.width >= 1.25:
                    split_horizontally = True

                max_split = (self.height if split_horizontally else self.width) - Leaf.MIN_SIZE
                if max_split <= Leaf.MIN_SIZE:
                    return False  # Too small to split

                split_point = random.randint(Leaf.MIN_SIZE, max_split)

                if split_horizontally:
                    self.left_child = Leaf(self.x, self.y, self.width, split_point)
                    self.right_child = Leaf(self.x, self.y + split_point, self.width, self.height - split_point)
                else:
                    self.left_child = Leaf(self.x, self.y, split_point, self.height)
                    self.right_child = Leaf(self.x + split_point, self.y, self.width - split_point, self.height)

                return True

            # Creates rooms inside the leaves (or connects rooms if it's an inner leaf)
            def create_rooms(self, dungeon_controller):
                if self.left_child or self.right_child:
                    if self.left_child:
                        self.left_child.create_rooms(dungeon_controller)
                    if self.right_child:
                        self.right_child.create_rooms(dungeon_controller)

                    room1 = self.left_child.get_closest_room() if self.left_child else None
                    room2 = self.right_child.get_closest_room() if self.right_child else None

                    self.create_corridor(room1, room2, dungeon_controller)
                else:
                    if random.random() < config.ROOM_DENSITY:
                        room_width = random.randint(3, self.width - 2)
                        room_height = random.randint(3, self.height - 2)
                        room_x = random.randint(self.x + 1, self.x + self.width - room_width - 1)
                        room_y = random.randint(self.y + 1, self.y + self.height - room_height - 1)
                        self.room = Room(room_x, room_y, room_width, room_height)
                        dungeon_controller.rooms.append(self.room)

            # Creates a corridor between two rooms
            def create_corridor(self, room1, room2, dungeon_controller):
                if not room1 or not room2:
                    return

                x1, y1 = room1.center()
                x2, y2 = room2.center()

                # Randomly chooses between L-shaped corridor starting horizontally or vertically
                if random.choice([True, False]):
                    self.create_horizontal_corridor(x1, x2, y1, dungeon_controller)
                    self.create_vertical_corridor(y1, y2, x2, dungeon_controller)
                else:
                    self.create_vertical_corridor(y1, y2, x1, dungeon_controller)
                    self.create_horizontal_corridor(x1, x2, y2, dungeon_controller)

            # Helper function to get the closest room in a subtree
            def get_closest_room(self):
                if self.room:
                    return self.room
                rooms = []
                if self.left_child:
                    left_room = self.left_child.get_closest_room()
                    if left_room:
                        rooms.append(left_room)
                if self.right_child:
                    right_room = self.right_child.get_closest_room()
                    if right_room:
                        rooms.append(right_room)
                return min(rooms, key=lambda s: (s.x + s.y)) if rooms else None

            # Creates a horizontal corridor
            def create_horizontal_corridor(self, x1, x2, y, dungeon_controller):
                for x in range(min(x1, x2), max(x1, x2) + 1):
                    dungeon_controller.dungeon[y][x] = '.'

            # Creates a vertical corridor
            def create_vertical_corridor(self, y1, y2, x, dungeon_controller):
                for y in range(min(y1, y2), max(y1, y2) + 1):
                    dungeon_controller.dungeon[y][x] = '.'

            # Returns the room of the leaf (or tries to get it from children)
            def get_room(self):
                if self.room:
                    return self.room
                elif self.left_child:
                    return self.left_child.get_room()
                elif self.right_child:
                    return self.right_child.get_room()
                return None

        # Initializes the dungeon with walls
        self.dungeon = [['#' for _ in range(config.DUNGEON_WIDTH)] for _ in range(config.DUNGEON_HEIGHT)]

        root = Leaf(0, 0, config.DUNGEON_WIDTH, config.DUNGEON_HEIGHT)
        leaves = [root]

        # Performs successive splits until no longer possible
        active_split = True
        while active_split:
            active_split = False
            for leaf in leaves[:]:
                if not leaf.left_child and not leaf.right_child:
                    if leaf.split():
                        leaves.append(leaf.left_child)
                        leaves.append(leaf.right_child)
                        active_split = True

        # Creates rooms inside the leaves and connects them
        root.create_rooms(self)

        # Marks the rooms on the map (replacing walls '#' with floor '.')
        for room in self.rooms:
            for y in range(room.y, room.y + room.height):
                for x in range(room.x, room.x + room.width):
                    self.dungeon[y][x] = '.'

        return self.dungeon