from effects import Effect
from character import Character


class Spell:
    def __init__(self, name, cost, effect, duration, amount = 0):
        # Appearance
        self.name = name

        # mana cost
        self.cost = cost

        # Effect data
        self.effect = effect
        self.amount = amount
        self.duration = duration
    
    def cast(self, target: Character):
        target.effects.append(Effect(self.effect, self.duration, self.amount))
        print(f'Casted {self.name} on {target.name}')

    def info(self):
        return f'- {Effect.info(self.effect, self.amount)} for {self.duration} turns'