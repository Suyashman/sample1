import json

FILENAME = "expenses.json"

def load_expenses():
    try:
        with open(FILENAME,"r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []



def save_expenses(expenses):
    with open(FILENAME,"w") as file:
        json.dump(expenses,file,indent = 4)