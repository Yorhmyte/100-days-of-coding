#enemies = 10
#def health_strength():
#    enemies = 2
#    print(f"How many: {enemies}")
#health_strength()
#print(enemies)

game_level =3
def creat_enemies():
    enemies = ["Skeleton", "Zombie", "Alien"]
    if game_level < 5:
        new_enemy = enemies[0]
    print(new_enemy)
creat_enemies()