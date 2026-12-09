from itertools import product

variables = input("Enter variables: ").split()
expression = input("Enter logical expression: ")

print(*variables, "Result", sep="\t")

for values in product([False, True], repeat=len(variables)):
    data = dict(zip(variables, values))
    result = eval(expression, {"__builtins__": {}}, data)
    print(*map(int, values), int(result), sep="\t")
