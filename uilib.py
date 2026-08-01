import msvcrt as m
from time import sleep

# selects an item in a list using key presses, returns the id of item selected or -1 if Enter pressed

def printStats(*entities):
    for e in entities:
        print(f'{e.name}: {e.health}/{e.maxHP} HP, {e.mana}/{e.maxMP} mana')

def select(mainList, currentId = 0):
    mainId = currentId

    while(True):
        inp =  bytes()
        while(inp not in [b'\xe0', b'\000', b'\r', b'\x1b']):
            sleep(0.1)
            inp = m.getch()

        if inp == b'\r': # Enter pressed
            return -1
        if inp == b'\x1b': # Esc key pressed
            return -2
        
        inp = m.getch()
        if inp == b'H': # Key Up pressed
            mainId -= 1
            if mainId < 0:
                mainId = len(mainList)-1
            break
        elif inp == b'P': # Key Down pressed
            mainId += 1
            if mainId > len(mainList)-1:
                mainId = 0
            break
        else: # Other key pressed
            continue
    
    return mainId