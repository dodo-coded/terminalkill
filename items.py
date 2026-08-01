from effects import Effect
from character import Character


class Item:
    def __init__(self, name, effect, duration, amount):
        # Appearance
        self.name = name

        # Effect data
        self.effect = effect
        self.amount = amount
        self.duration = duration

    def use(self, target: Character):
        target.effects.append(Effect(self.effect, self.duration, self.amount))
        print(f'Used {self.name}')

    def info(self):
        return f'- {Effect.info(self.effect, self.amount)} for {self.duration} turns'