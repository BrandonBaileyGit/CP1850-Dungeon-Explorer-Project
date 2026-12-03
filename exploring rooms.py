import random
def explore():
    if choice == 1:
        random = random_randint(1,10)
        if random == 10:
            empty= empty_room(empty)
        elif random == 8 or random == 9: # this is for healing potion encounter
            print("You found  Healing Potion!")
            print("The Potion has been added to your inventory")
            inventory.append("Healing Potion")
        elif random == 1 or random == 2 or random == 3 or random == 4:
            """enter monster encounter"""
            pass
        elif random == 5 or random == 6 or random == 7:# this is for treasure encounter
            gold = random_randint(1,100)
            print("You discovered a Treasure Chest")
            print(f"You found {gold} Gold!")
            print(f"Total Gold: {total_gold}")
        
                    


if __name__=="__explore__":
    explore()
