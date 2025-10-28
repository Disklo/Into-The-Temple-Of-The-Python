from .ammunition import Ammunition

class Arrow(Ammunition):
    def __init__(self, name: str, description: str, weight: float, value: int):
        super().__init__(name, description, weight, value, "arrow")
