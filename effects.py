from character import Character

class Effect:
    def __init__(self, effectType, duration, amount = 0):
        self.effectType = effectType
        self.duration = duration
        self.amount = amount
        
    def update(self, target: Character):
        if(self.duration==0):
            return False
        match(self.effectType):
            case 'regen health': 
                self.heal(target)
            case 'regen mana': 
                self.regenMana(target)
            case 'damage': 
                self.damage(target)
            case 'freeze': 
                self.freeze(target)
            case 'buff damage': 
                self.buffDmg(target)
            case 'buff crit': 
                self.buffCrit(target)
        self.duration -= 1
        return True
        
    def heal(self, target: Character):
        target.hurt(-self.amount)
    
    def regenMana(self, target: Character):
        target.regenMana(self.amount)
        
    def damage(self, target: Character):
        target.hurt(self.amount)
        
    def freeze(self, target: Character):
        target.canMove = False
    
    def buffDmg(self, target: Character):
        target.damage += self.amount

    def buffCrit(self, target: Character):
        target.crit += self.amount

    def info(effect, amount):
        match(effect):
            case 'regen health': 
                return f'regenerates {amount} health'
            case 'regen mana': 
                return f'regenerates {amount} mana'
            case 'damage': 
                return f'deals {amount} damage'
            case 'freeze': 
                return 'freezes the target'
            case 'buff damage': 
                return f'buffs your damage by {amount}'
            case 'buff crit': 
                return f'buffs your crit by {amount}'