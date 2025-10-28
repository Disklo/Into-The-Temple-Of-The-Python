from abc import ABC


class StatusEffect(ABC):
    def __init__(self, name: str, duration: int, potency: float):
        self.name = name
        self.duration = duration
        self.potency = potency

    def apply(self, target: 'Character'):
        pass

    def remove(self, target: 'Character'):
        pass

    def tick(self, target: 'Character'):
        pass
