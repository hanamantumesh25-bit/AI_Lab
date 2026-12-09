def is_variable(x):
    return isinstance(x, str) and x.islower()

def unify(x, y, subst=None):
    if subst is None:
        subst = {}
    if subst is None:
        return None
    if x == y:
        return subst
    if is_variable(x):
        return unify_var(x, y, subst)
    if is_variable(y):
        return unify_var(y, x, subst)
    if isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y):
        return unify(x[1:], y[1:], unify(x[0], y[0], subst))
    return None

def unify_var(var, x, subst):
    if var in subst:
        return unify(subst[var], x, subst)
    if x in subst:
        return unify(var, subst[x], subst)
    subst[var] = x
    return subst

if __name__ == "__main__":
    # Represent Knows(John, x) as ('Knows', 'John', 'x')
    expr1 = ('Knows', 'John', 'x')
    expr2 = ('Knows', 'y', 'Alice')

    result = unify(expr1, expr2)
    print("Unification Substitution:", result)

