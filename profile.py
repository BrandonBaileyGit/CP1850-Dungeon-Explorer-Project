def Starting_Game():
    player_name = input("Enter Name: ")
    health = 100
    gold = 0
    rooms_explored = 0
    inventory = []
def main_menu():
    print("\n===== Dungeon Explorer =====\n")

    print (f"Player: {player_name}\n")
    print(f"Health: {health}\n")
    print(f"Gold: {gold}\n")
    print(f"Rooms Explored {rooms_explored}\n")
    print("1. Explore Next Room")
    print("2. View Inventory")
    print("3. Use Healing Potion")
    print("4. Save Game")
    print("5. Quit Game")

    choice = input("\nEnter your choice: ")
    
