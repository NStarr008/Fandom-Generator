import random
Classes = ["Fighter", "Rogue", "Magician", "Cleric"]
Races = ["Human", "Elf", "Dwarf"]
Moral_State = ["Good", "Neutral", "Evil"]
Moral_Axis = ["Lawful", "Chaotic", "Absolute"]

def backend_morals_axis():
    alignment_axis = ""
    axis_num = random.randint(1, 5)
    if axis_num == 1:
        alignment_axis = Moral_Axis[0]
    elif axis_num == 2 or axis_num == 3:
        alignment_axis = Moral_Axis[1]
    else: 
        alignment_axis = Moral_Axis[2]
    return alignment_axis
    
def backend_morals():
    alignment_num = random.randint(1, 5)
    alignment = ""
    if alignment_num == 1:
        alignment = Moral_State[0]
    elif alignment_num == 2 or alignment_num == 3:
        alignment = Moral_State[1]
    else:
        alignment = Moral_State[2]
        
    return alignment

def backend_race():
    race_num = random.randint(1, 11)
    race_char = ""
    if race_num <= 5:
        race_char = Races[0]
    elif race_num > 5 and race_num <= 8:
        race_char = Races[1]
    else:
        race_char = Races[2]
    return race_char

def backend_stats(stren, intel, wis, dext, constit, charis):
    stats_statement = ("Your Strength, Intelligence, Wisdom, Dexterity, Constitution and Charisma are: S|" + str(stren) + "|  I|" + str(intel) + "|  W|" + str(wis) + "|  D|" 
    + str(dext) + "|  CON|" + str(constit) + "|  CHA|" + str(charis) + "|")
    return stats_statement

def backend_class(stren, intel, wis, dext):
    if stren >= intel and stren >= wis and stren >= dext:
        return str(Classes[0])
    elif intel >= wis and intel >= dext:
        return str(Classes[1])
    elif wis >= dext:
        return str(Classes[2])
    else:
        return str(Classes[3])


