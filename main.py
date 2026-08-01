from character import Character, Player, Monster
from spells import Spell
from items import Item
from uilib import select, printStats

import msvcrt as m
from os import system
from time import sleep
from random import choice

title = '''                                
 ▀█▀ █▀▀ █▀█ █▀▄▀█ █ █▄ █ ▄▀█ █   █▄▀ █ █   █
  █  ██▄ █▀▄ █ ▀ █ █ █ ▀█ █▀█ █▄▄ █ █ █ █▄▄ █▄▄
              a text-based RPG
'''
controls = "(ARROW UP/DOWN to choose option, ENTER to select, ESC to exit)"

# CONFIG
HEAL_AFTER_BATTLE = True
STARTING_COINS = 1000

# ------------ SETUP ------------
# possible effects:
# 'regen health'
# 'regen mana'
# 'damage'
# 'freeze'
# 'buff damage'
# 'buff crit'
shopWares = {
'------SPELLS------': -1,
'Fire Pit': 50,
'Weakness Aura': 60,
'Snowgrave': 100,
'-------ITEMS------': -1,
'Protein Bar': 45,
'Star Potion': 30,
'Blood Chalice': 25,
'-----UPGRADES-----': -1,
'Increase Max Health': 30,
'Increase Damage': 50
}
shopStorage = {
'Fire Pit': Spell('Fire Pit', effect='damage', cost=40, duration=4, amount=10),
'Weakness Aura': Spell('Weakness Aura', effect='buff damage', cost=60, duration=3, amount=-10),
'Snowgrave': Spell('Snowgrave', effect='freeze', cost=80, duration=2),
'Protein Bar': Item('Protein bar', 'buff damage', duration=4, amount=8),
'Star Potion': Item('Star Potion', 'regen mana', duration=5, amount=15),
'Blood Chalice': Item('Blood Chalice', 'regen health', duration=1, amount=40),
'Increase Max Health': [20, 'maxHP', 'health'],
'Increase Damage': [5, 'damage']
}


enemies = [{
    'name': 'Skull',
    'maxHP': 100,
    'damage': 10,
    'crit': 15,
    'coins': 52
},{
    'name': 'Snake',
    'maxHP': 80,
    'damage': 10,
    'crit': 50,
    'coins': 65
},{
    'name': 'Goblin',
    'maxHP': 140,
    'damage': 5,
    'crit': 5,
    'coins': 89
}]


# ------------ COMBAT FUNCTIONS ------------
def createEnemy():
    ob = choice(enemies)
    return Monster(ob['name'],ob['maxHP'],ob['damage'],ob['crit'],0,ob['coins'])

# player choice and action
def action(enemy):
    res = 0
    while(True):
        goBack = False

        # MOVE CHOICE
        while(True):
            if res == -2:
                return False
            if res == -1:
                break
            else:
                moveId = res
            system('cls')
            print(controls)
            printStats(player, enemy)
            
            for i in range(len(moves)):
                if i == moveId:
                    print('\t>',moves[i])
                else:
                    print('\t-',moves[i])
            res = select(moves, moveId)
        
        res = 0
        system('cls')
        match(moves[moveId]):
            # ----------- ATTACKING -----------
            case 'Attack':
                if player.check():
                    player.attack(enemy)
            
            # ----------- SPELL USE -----------
            case 'Spell':
                if player.check():
                    spells = []
                    for el in player.spells:
                        spells.append(el.name)
                    spellId = 0

                    while(True):
                        if res == -2:
                            goBack = True
                            break
                        if res == -1:
                            break
                        else:
                            spellId = res
                        
                        system('cls')
                        print(controls)
                        printStats(player, enemy)
                        print('Avaliable spells:')
                        for i in range(len(spells)):
                            if i == spellId:
                                print('\t>',spells[i],player.spells[i].info())
                            else:
                                print('\t-',spells[i],player.spells[i].info())
                        res = select(spells, spellId)
                    res = 0
                    if goBack:
                        continue
                    if not player.cast(spellId, enemy):
                        print('cannot cast the spell, insufficient mana!')
                        sleep(1.5)
                        continue

            
            # ----------- ITEM USE -----------
            case 'Item':
                if player.check():
                    items = []
                    for el in player.items:
                        items.append(el.name)
                    itemId = 0

                    while(True):
                        if res == -2:
                            goBack = True
                            break
                        if res == -1:
                            break
                        else:
                            itemId = res
                        
                        system('cls')
                        #print enemy sprite
                        print(controls)
                        printStats(player, enemy)
                        print('Avaliable items:')
                        for i in range(len(items)):
                            if i == itemId:
                                print('\t>',items[i],player.items[i].info())
                            else:
                                print('\t-',items[i],player.items[i].info())
                        res = select(items, itemId)
                    res = 0
                    if goBack:
                        continue
                    player.useItem(itemId)

            # ----------- WAITING -----------
            case 'Wait':
                pass
        return True
        

player = Player(name='Player', maxHP=100, damage=20, crit=30, maxMP=100)
player.coins = STARTING_COINS

locations = ['Shop', 'Combat','Journey\'s End']
locationId = 0

moves = ['Attack','Spell','Item','Wait']
moveId = 0
res = 0



# -----------------------------
# --------- SHOP LOOP ---------
# -----------------------------
def shop():
    res = 0
    shopping = True

    while(shopping):
        shopList = []
        for key, val in shopWares.items():
            if val > 0:
                shopList.append(key)
        shopListId = 0

        while(True):
            if res == -2: # leave shop
                shopping = False
                break
            if res == -1:
                break
            else:
                shopListId = res
            system('cls')
            print('Coins: ',player.coins)
            print(controls)

            for key, val in shopWares.items():
                if val > 0:
                    if key == shopList[shopListId]:
                        print('\t>',key,'-',val,'coins')
                    else: print('\t-',key,'-',val,'coins')
                elif val == 0:
                    print('\t-',key,' (out of stock)')
                else:
                    print('\t',key)
            res = select(shopList, shopListId)
        res = 0
        if not shopping:
            continue

        if(shopWares[shopList[shopListId]] > player.coins):
            system('cls') 
            print('not enough currency, try slaying some monsters')
            sleep(1.5)
            continue
        else:
            item = shopList[shopListId]
            player.coins -= shopWares[item]
            if isinstance(shopStorage[item], Spell): # buying spells
                player.spells.append(shopStorage[item])
                shopWares[item] = 0

            elif isinstance(shopStorage[item], Item): # buying items
                player.items.append(shopStorage[item])

            else: # buying upgrades
                
                for i in range(1,len(shopStorage[item])):
                    boost = shopStorage[item][0] + getattr(player, shopStorage[item][i])
                    setattr(player, shopStorage[item][i], boost)



# -------------------------------
# --------- COMBAT LOOP ---------
# -------------------------------
def fight():
    global gameOn
    res = 0
    enemy = createEnemy()
    combating = True
    while(combating):
        if not action(enemy):
            combating = False
            continue
        
        player.update()
        enemy.update()

        if enemy.health<=0:
            player.coins += enemy.coins
            system('cls')
            print(f'The {enemy.name} was defeated!')
            print(f'You got {enemy.coins} coins')
            sleep(1.5)
            combating = False
            continue
        
        sleep(.8)
        # ------- ENEMY MOVE -------
        if enemy.check():
            enemy.attack(player)
        if player.health<=0:
            system('cls')
            print('You died, game over!')
            gameOn = False
            combating = False
            continue
        
        sleep(1.5)
    if HEAL_AFTER_BATTLE:
        player.hurt(-300)



# -----------------------------
# --------- BOSS LOOP ---------
# -----------------------------
def bossFight():
    boss = Character("PowerShell", maxHP=1000, damage=50, crit=30, maxMP=200, manaRegen=40)
    while(boss.health>500):
        #phase 1 - normal attacks, sometimes spells
        pass
    while(boss.health>250):
        #phase 2 - mostly spells
        pass
    while(boss.health>0):
        #phase 3 - enrage
        pass



# ----------------------------------------
# ------------ MAIN GAME LOOP ------------
# ----------------------------------------
gameOn = True
while(gameOn):
    goBack = False
    res = 0
    # LOCATION CHOICE
    while(True):
        if res == -2: # leave game
            gameOn = False
            break
        if res == -1:
            break
        else:
            locationId = res
        system('cls')
        print(title)
        print(controls)
        for i in range(len(locations)):
            if i == locationId:
                print('\t>',locations[i])
            else:
                print('\t-',locations[i])
        res = select(locations, locationId)
    res = 0
    if not gameOn:
        continue

    match(locations[locationId]):
        case 'Shop':
            shop()
        case 'Combat':
            fight()
        case 'Journey\'s End':
            final = ['Yes','No']
            finalAnswer = 0
            while(True):
                if res == -2: # leave to the menu
                    goBack = True
                    break
                if res == -1:
                    break
                else:
                    finalAnswer = res
                system('cls')
                print('\n\tThe final boss of TERMINALKILL is upon you.') 
                print('\t   Are you ready to take its challenge?')
                print('\t (Once you\'re in, there\'s no coming back)')
                for i in range(len(final)):
                    if i == finalAnswer:
                        print('\t\t\t>',final[i])
                    else:
                        print('\t\t\t-',final[i])
                res = select(final, finalAnswer)
            match(final[finalAnswer]):
                case 'Yes':
                    pass
                case 'No':
                    continue