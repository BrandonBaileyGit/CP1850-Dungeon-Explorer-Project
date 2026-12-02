import random

def treasure(gold):
    amount = random.randit(10, 30)
    gold += amount

    print("You've discovered a treasure chest!!")
    print(f'You found {amount} gold!!')
    print(f"Total gold: {gold}")

    return gold