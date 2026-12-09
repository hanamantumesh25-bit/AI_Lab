def unify(e1, e2):
    substitution = {}

    if len(e1) != len(e2):
        return "Unification failed"

    for a, b in zip(e1, e2):
        a = substitution.get(a, a)
        b = substitution.get(b, b)

        if a == b:
            continue
        elif a.islower():
            substitution[a] = b
        elif b.islower():
            substitution[b] = a
        else:
            return "Unification failed"

    return substitution

e1 = input("Enter first expression: ").split()
e2 = input("Enter second expression: ").split()

print("Result:", unify(e1, e2))
