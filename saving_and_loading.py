import pickle
def save():
    with open("save.pkl", "wb") as file:
        pickle.dump(inventory, file)
def load():
    with open("save.pkl", "rb") as file:
        load = pickle.load(file)
    print(load)
    
