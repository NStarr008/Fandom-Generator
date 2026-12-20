import BT_main
import DND_main
choice = ""
accepted_gens = {
    "Battletech" : BT_main.run_battletech,
    "DND" : DND_main.run_dnd,
}
print("Welcome to the Fandom Generator.")
print("Below are the current menu options:")
print("For precision, please use the first term as written.")
print("For example, to select Battletech, type Battletech.")
while choice != "End Session":
    print("---------------------------")
    print(" I. Battletech Generator")
    print(" I. DND Generator")
    print(" I. More to be added later!")
    print(" I. End Session.")
    choice = input("Pick your generator: ")
    if choice in accepted_gens:
        accepted_gens[choice]()
    elif choice != "End Session":
        print("Please pick from the available generators.")
else:
    print("Live brightly, always.")
    