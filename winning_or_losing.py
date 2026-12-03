def main():
    if rooms_explored == 10 and health >0:
        print("================================")
        print("         CONGRATULATIONS!     ")
        print("================================")
        print(f"{player_name} has escaped the dungeon!")
        print(f"Rooms Explored: {rooms_explored}")
        print(f"Remaining Health: {health}")
        print(f"Total Gold: {gold}")
        print("You Win!")
    elif health <0:
        print(f"Rooms Explored: {rooms_explored}")
        print(f"Remaining Health: {health}")
        print(f"Total Gold: {gold}")
        print("You Lose!")
        
if __name__=="__main__":
    main()
