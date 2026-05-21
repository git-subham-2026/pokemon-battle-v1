pikachu_moves = {
    "thunderbolt" : 20,
    "quick attack" : 15
}
charizard_moves = {
    "flamethrower" :20,
    "dragon claw" : 15
}


class Pokemon:
    def __init__(self, name, hp, pokemon_moves):
        self.name = name
        self.hp = hp
        self.pokemon_moves = pokemon_moves
    
    def attack(self, enemy, move):
        print(self.name, "used", move)
        enemy.hp -= self.pokemon_moves[move]
        if enemy.hp <= 0:
            print(enemy.name, "fainted!")
        else:
            print(enemy.name, "has", enemy.hp, "left!")
