from random import shuffle, choice

class Character:
    def __init__(self, name, maxHP, damage, crit, maxMP, manaRegen = 20):
        #appearance
        self.name = name

        #health
        self.maxHP = maxHP
        self.health = maxHP
        
        #mana (spells)
        self.maxMP = maxMP
        self.mana = maxMP
        self.naturalManaRegen = manaRegen

        #base damage
        self.baseDMG = damage
        self.damage = damage
        #critical strike chance (%)
        self.baseCRIT = crit
        self.crit = crit
        
        # list of active effects - class Effect
        self.effects = []
        self.canMove = True

        # list of possible spells - class Spell
        self.spells = []


    # ACTION methods
    def attack(self, target):
        if(self.rollCrit()):
            damage = int(self.damage*1.5)
        else:
            damage = self.damage
        target.hurt(damage)
        print(f'{self.name} attacked {target.name} for {damage} damage')

    def cast(self, spellId, target):
        cost = self.spells[spellId].cost
        if  cost <= self.mana:
            self.spells[spellId].cast(target)
            self.mana -= cost
            return True
        else:
            return False

    # STAT CHANGE methods
    def hurt(self, amount):
        self.health -= amount
        if self.health>self.maxHP: self.health = self.maxHP

    def regenMana(self, amount):
        self.mana += amount
        if self.mana>self.maxMP: self.mana = self.maxMP
    
    # STATUS methods
    def check(self): #checks if the character can perform an action
        if(self.canMove):
            return True
        else: 
            print(f'{self.name} is frozen and cannot move!')
            return False

    def update(self):
        self.regenMana(self.naturalManaRegen)
        self.damage = self.baseDMG
        self.crit = self.baseCRIT
        self.canMove = True
        self.updateEffects()
    
    # OTHER methods
    def rollCrit(self):
        chances = []
        for i in range(self.crit):
            chances.append(True)
        for i in range(100-self.crit):
            chances.append(False)    
        shuffle(chances)
        if(choice(chances)):
            return True
        else: return False
        
    def updateEffects(self):
        for eff in self.effects:
            if not eff.update(self):
                self.effects.remove(eff)
            
class Player(Character):
    def __init__(self, name, maxHP, damage, crit, maxMP):
        super().__init__(name, maxHP, damage, crit, maxMP)
        # self.equipment = {
            # 'weapon': None,
            # 'armor': None,
            # 'accessory': None
        # }
        
        self.items = []

        self.coins = 0

    def useItem(self, itemid):
        self.items[itemid].use(self)
        self.items.remove(self.items[itemid])

class Monster(Character):
    def __init__(self, name, maxHP, damage, crit, maxMP, coins):
        super().__init__(name, maxHP, damage, crit, maxMP)
        self.coins = coins