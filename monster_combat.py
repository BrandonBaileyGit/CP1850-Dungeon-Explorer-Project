import random

def monster_combat(health, gold):
    monster = random.randit(1, 3)

    if monster == 1:
        name = "Goblin"
        monster_health = 20
        min_damage = 3
        max_damage = 8

    elif monster == 2:
        name = "Skeleton"
        monster_health = 30
        min_damage = 5
        max_damage = 10

    else:
        name = "Orc"
        monster_health = 40
        min_damage = 7
        max_damage = 12

    print("A random {name} appears!!")

    while health > 0 and monster_health > 0:
        print(f'Your health: {health}')
        print(f'{name} health: {monster_health}')

        print("1. Attack")
        print("2. Run Away")

        choice = input("Enter your choice: ")

        if choice == "1":
            damage = random.randint(8, 15)
            monster_health -= damage

            print(f'You dealt {damage} damage!!')

            if monster_health <= 0:
                print("Monster defeated!!")
                gold += 10
                print("You earned 10 gold!!")
                break
        elif choice == "2":
            escape = random.radnint(1, 2)

            if escape == 1:
             print("You escaped!!")
             break
            else:
                print("Escape failed!!")

        else:
            print("Invalid choice")
            print()
            continue

        damage = random.randit(min_damage, max_damage)
        health -= damage

        if health < 0:
            health = 0

        print(f"The {name} dealt {damage} damage!!")

    return health, gold
