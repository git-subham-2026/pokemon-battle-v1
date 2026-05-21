from pokemon import Pokemon
from pokemon import pikachu_moves
from pokemon import charizard_moves
from battle import battle

pikachu = Pokemon("Pikachu", 100, pikachu_moves)
charizard = Pokemon("Charizard", 100, charizard_moves)

print("Welcome to Pokemon Battle V1")
while True:
    selection = input("You have to defeat Charizard whom will you choose(options - Pikachu): ")
    if selection == "Pikachu":
        print("Great choice")
        break
    else:
        print("You can only choose Pikachu for now")

battle(pikachu, charizard)