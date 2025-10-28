from abc import ABC

class Item(ABC):
    def __init__(self, name: str, description: str, weight: float, value: int):
        self.name = name
        self.description = description
        self.weight = weight
        self.value = value
