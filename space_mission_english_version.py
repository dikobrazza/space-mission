import random

choice = " "
# === GREETING ===
print("Hello! My name is Dubina. I'm your onboard computer.")
print("You're in a scientific mission, your role: captain.")
print("Please enter the name of the mission and your name below.")
ship = input("Name of the ship:")
captain_name = input("Captain's name:")
print("The on-board computer 'Dubina' is running.")
print("Shi[]", ship, "ready for the expedition.")
# === DATA ABOUT FUEL, BODY, SCIENTIFIC DATA ===
stats = (100, 100, 0)
# === RANDOM PROBLEMS ===
all_problems = ["Meteor shower", "Saving the Atlantis-7 crew", "Space object", "Technical failure", "Discovery of the planet"] 
current_problems = random.sample(all_problems, 1)
for problem in current_problems:
    print(f"Attention: {problem}!")
#=== TECHNICAL FAILURE ===
if problem == "Technical failure":
    print(
"""

The ship recorded a technical malfunction.


What to do?
1 - Continue the flight
2 - Fix the malfunction

""")
    choice = input("1 or 2?")
    if choice == "2":
        print("Technical failured fixed.")
        stats = (stats[0] - 12, stats[1] - 3, stats[2] + 5)
    elif choice == "1":
        print("You continued the flight.")
        stats = (stats[0] - 15, stats[1] - 20, stats[2] + 0)

# === SAVING THE ATLANTIS-7 CREW===
elif problem == "Saving the Atlantis-7 crew":
    print(
"""
Attention! The on-board computer 'Dubina' recorded an unknown radio signal.

This radio signal is coming from Mars.

Change the flight path and fly to Mars?
1 - yes
2 - no
""")
    choice = input("1 or 2?")
elif choice == "1":
    print("You found the lost crew on the Atlantis-7 mission.")
    print("Now on the", ship,"live the Atlantis-7 crew")
    stats = (stats[0] - 40, stats[1] - 13, stats[2] + 85)
elif choice == "2":
    stats = (stats[0] - 10, stats[1] - 2, stats[2] + 0)
    print(ship,"is not flying to Mars.")
    
# === METEOR SHOWER ===
elif problem == "Meteor shower":
    print("Attention! There is a meteor shower ahead!")
    print("We'll have to either:")
    print("1 - Manoevering between meteorites")
    print("2 - Hand it back ")
    choice = input("1 or 2?")
elif choice == "2":
    print("We're going back!")
    stats = (stats[0] - 20, stats[1] - 2, stats[2] + 0)
elif choice == "1":
    print("We're sneaking throigh meteorites.")
    print("A small piece of meteorite got caught on our ship. You took it and did an examination.")
    stats = (stats[0] - 40, stats[1] - 94, stats[2] - 85)

# === SPACE OBJECT ===
elif problem == "Space object":
    print("An unidentified space object is ahead!")
    print("What are we going to do?")
    print("1 - We'll fly up and find out what it is.")
    print("2 - We'll fly by")
    choice = input("1 or 2")
elif choice == "2":
    print("You flew past an unknown object.")
    stats = (stats[0] - 15, stats[1] - 1, stats[2] + 0)
elif choice == "1":
    print("It was just space junk! We lost precious fuel!")
    stats = (stats[0] - 30, stats[1] - 2, stats[2] + 50)
# === DISCOVERY OF THE PLANET ===
elif problem == "Discovery of the planet":
    print("Attention! A planet has been discoveres right on the course.")
    print("What should we do?")
    print("1 - We'll fly up and find out what kind of planet it is!")
    print("2 - We need to save the fuel. We're flying by.")
    choice = input("Это же такой научный прорыв!!! Надо подлететь я думаю")
elif choice == "2":
    print("We follow the trajectory of the path and do not fly to the planet.")
    stats = (stats[0] - 20, stats[1] - 1, stats + 0)
elif choice == "1":
    print("You decided to fly to an exoplanet.")
    stats = (stats[0] - 40, stats[1] - 20, stats[2] + 99)    
def prepare_report(ship, captain_name, stats, text):
    with open("mission.txt", "w", encoding="utf-8") as file:
        file.write("=========================")
        file.write("     EXPEDITION REPORT   ")
        file.write("=========================")
        file.write(f"Ship: {ship}\n")
        file.write(f"Captain:{captain_name}\n")
        file.write(f"Fuel residue:  {stats[0]} %\n")
        file.write(f"Condition of the body: {stats[1]}\n")
        file.write(f"Scientific data:  {stats[2]}\n")
        file.write("RESULT:")
        file.write(text)
if stats[2] >= 45:
    text = "SCIENTIFIC OUTSTANDING EXPEDITION"
elif stats[0] <= 20 or stats[1] <= 20:
    text = "UNSUCCESSFUL EXPEDITION"
else:
    text = "SUCCESSFUL EXPEDITION"
    prepare_report(ship, captain_name, stats, text)

with open("mission.txt", "r", encoding="utf-8") as file:
    content= file.read()
    print(content)