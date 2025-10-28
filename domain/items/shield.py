from .equipment import Equipment

class Shield(Equipment):
    def __init__(self, name: str, description: str, weight: float, value: int):
        super().__init__(name, description, weight, value, slot="off_hand")
