import random
def battle(pokemon1, pokemon2):
    while pokemon2.hp > 0 and pokemon1.hp > 0:
        print("its", pokemon1.name, "'s turn!")
        print(list(pokemon1.pokemon_moves.keys()))
        while True:
            player_move_selection = input("choose one move : ")
            if player_move_selection in pokemon1.pokemon_moves:
                break
            else:
                print("there is no such move as ", player_move_selection)
                print(list(pokemon1.pokemon_moves.keys()))
        pokemon1.attack(pokemon2, player_move_selection)
        if pokemon2.hp <= 0:
            print(pokemon1.name, "is the winner!")
            break
        print("its", pokemon2.name, "'s turn!")
        enemy_moves_in_list = list(pokemon2.pokemon_moves.keys())
        enemy_moves = random.choice(enemy_moves_in_list)
        pokemon2.attack(pokemon1, enemy_moves)
        if pokemon1.hp <= 0:
            print(pokemon2.name, "is the winner!")
            break