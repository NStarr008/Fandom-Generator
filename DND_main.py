import DND_backend
import random
def run_dnd():
    print("Welcome to the DND Character Creator!")
    play_again = "yes"
    while play_again == "yes":
        stren = random.randint(8, 17)
        intel = random.randint(8, 17)
        wis = random.randint(8, 17)
        dext = random.randint(8, 17)
        constit = random.randint(8, 17)
        charis = random.randint(8, 17)
        print("Let's get started on your character.")
        print("To start with, your morality is " + str(DND_backend.backend_morals_axis()) +
            " " + str(DND_backend.backend_morals()) + ".")
        print("And your race? Well, that should be obvious, no? " + str(DND_backend.backend_race()) + ".")
        print (DND_backend.backend_stats(stren, intel, wis, dext, constit, charis))
        print("With these stats, fate has clearly intended you to be a " + DND_backend.backend_class(stren, intel, wis, dext) + ".")
        print("Your level is " + str(random.randint(1, 10)) + ".")
        play_again = input("Do you want another character (yes/no)?")
    else: 
        print("Fight, and write your story.")