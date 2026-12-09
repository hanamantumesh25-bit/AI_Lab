facts = {"A", "B"}

rules = {
    "C": ["A", "B"],
    "D": ["C"],
    "E": ["D"]
}

def backward(goal):
    print("Checking:", goal)

    if goal in facts:
        return True

    if goal not in rules:
        return False

    for condition in rules[goal]:
        if not backward(condition):
            return False

    return True

goal = input("Enter goal: ")

if backward(goal):
    print("Goal proved!")
else:
    print("Goal not proved")
