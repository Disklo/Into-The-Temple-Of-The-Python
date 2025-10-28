from abc import ABC

class Entity(ABC):
    def __init__(self, x: int, y: int, char: str, color: str, name: str, blocks_movement: bool = True):
        self.x = x
        self.y = y
        self.char = char
        self.color = color
        self.name = name
        self.blocks_movement = blocks_movement
