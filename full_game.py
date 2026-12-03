import random
import pickle
import os


def Starting_Game():
    player_name = input("Enter Name: ")
    health = 100
    gold = 0
    rooms_explored = 0
    inventory = []
    main_menu(player_name, health, gold, rooms_explored, inventory)

def main_menu(player_name, health, gold, rooms_explored, inventory):

    while health > 0 and rooms_explored < 10:

        print("\n===== Dungeon Explorer =====\n")
        print(f"Player: {player_name}")
        print(f"Health: {health}")
        print(f"Gold: {gold}")
        print(f"Rooms Explored: {rooms_explored}/10")
        print()
        print("1. Explore Next Room")
        print("2. View Inventory")
        print("3. Use Healing Potion")
        print("4. Save Game")
        print("5. Quit Game")
        print()

        choice = input("\nEnter your choice: ")

        if choice == "1":
            health, gold = explore(health, gold, inventory)

            if health > 0:
                rooms_explored += 1

        elif choice == "2":
            view_inventory(inventory)

        elif choice == "3":
            health = use_of_healing(health, inventory)

        elif choice == "4":
            save_game(player_name, health, gold,
                      rooms_explored, inventory)

        elif choice == "5":
            return

        else:
            print("Invalid choice")

    game_result(player_name, health, gold, rooms_explored)

def monster_combat(health, gold):
    monster = random.randint(1, 3)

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

    print(f"A wild {name} appears!!")
    print(f'Your health: {health}')

    while health > 0 and monster_health > 0:
        print(f'{name} health: {monster_health}')
        print()

        print("1. Attack")
        print("2. Run Away")
        print()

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
            escape = random.randint(1, 2)

            if escape == 1:
             print("You escaped!!")
             break
            else:
             print("Escape failed!!")

        else:
            print("Invalid choice")
            print()
            continue

        damage = random.randint(min_damage, max_damage)
        health -= damage

        if health < 0:
            health = 0

        print(f"The {name} dealt {damage} damage!!")
        print(f"Your health: {health}")

    return health, gold

def explore(health, gold, inventory):
    encounter = random.randint(1, 10)

    if encounter == 10:
        empty_room()

    elif encounter == 8 or encounter == 9:
        healing_potion(inventory)

    elif encounter == 1 or encounter == 2 or encounter == 3 or encounter == 4:
        health, gold = monster_combat(health, gold)

    elif encounter == 5 or encounter == 6 or encounter == 7:
        gold = treasure(gold)

    return health, gold

def empty_room():
    print("You enter a dark, empty room...")
    print("There is nothing here.")

def treasure(gold):
    amount = random.randint(10, 30)
    gold += amount

    print("You've discovered a treasure chest!!")
    print(f'You found {amount} gold!!')
    print(f"Total gold: {gold}")

    return gold

def use_of_healing(health, inventory):

    if "Healing Potion" in inventory:
        old_health = health
        health += 25

        if health > 100:
            health = 100

        inventory.remove("Healing Potion")

        print("You used a Healing Potion")
        print(f"Health restored: {health - old_health}")
        print(f"Current Health: {health}")
        print(f"Potions remaining: {len(inventory)}")

    else:
        print("You have no healing potions")

    return health

def healing_potion(inventory):

    inventory.append("Healing Potion")

    print("You discovered a Healing Potion")
    print("Potion added to inventory")

def view_inventory(inventory):

    if len(inventory) == 0:
        print("Your inventory is empty")

    else:
        for i, item in enumerate(inventory, start=1):
            print(f"{i}. {item}")

    print(f"Total items: {len(inventory)}")

def save_game(player_name, health, gold, rooms_explored, inventory):

    player = [player_name, health, gold, rooms_explored, inventory]

    with open("dungeon_save.dat", "wb") as file:
        pickle.dump(player, file)

    print("Game saved successfully!")

def load_game():

    if os.path.exists("dungeon_save.dat"):

        with open("dungeon_save.dat", "rb") as file:
            player = pickle.load(file)

        player_name, health, gold, rooms_explored, inventory = player

        print("Game loaded successfully!")

        main_menu(player_name, health, gold, rooms_explored, inventory)

    else:
        print("No saved game exists")

def game_result(player_name, health, gold, rooms_explored):
    if rooms_explored == 10 and health > 0:
        print("================================")
        print("         CONGRATULATIONS!     ")
        print("================================")
        print(f"{player_name} has escaped the dungeon!")
        print(f"Rooms Explored: {rooms_explored}")
        print(f"Remaining Health: {health}")
        print(f"Total Gold: {gold}")
        print("You Win!")
    elif health <= 0:
        print(f"Rooms Explored: {rooms_explored}")
        print(f"Remaining Health: {health}")
        print(f"Total Gold: {gold}")
        print("You Lose!")

def main():

    while True:
        print("\n===== Dungeon Explorer =====")
        print("1. New Game")
        print("2. Load Game")
        print("3. Exit")
        print()

        choice = input("Enter your choice: ")

        if choice == "1":
            Starting_Game()

        elif choice == "2":
            load_game()

        elif choice == "3":
            print("Goodbye!")
            break
            
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()