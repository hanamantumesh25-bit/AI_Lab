def resolve(ci, cj):
    resolvents = []
    for di in ci:
        for dj in cj:
            if di == f"~{dj}" or dj == f"~{di}":
                new_clause = (ci - {di}) | (cj - {dj})
                resolvents.append(frozenset(new_clause))
    return resolvents

def pl_resolution(kb, negated_query):
    clauses = set(kb) | {negated_query}
    new = set()

    while True:
        pairs = [(c1, c2) for i, c1 in enumerate(clauses) for j, c2 in enumerate(clauses) if i < j]
        for ci, cj in pairs:
            resolvents = resolve(ci, cj)
            if frozenset() in resolvents:  # Empty clause found -> Contradiction
                return True
            new.update(resolvents)

        if new.issubset(clauses):
            return False
        clauses.update(new)

if __name__ == "__main__":
    # KB: (~P v Q), (P)  |  Query: Q  -> Negated Query: (~Q)
    kb = [frozenset(['~P', 'Q']), frozenset(['P'])]
    neg_query = frozenset(['~Q'])

    print("Query proved by Resolution:", pl_resolution(kb, neg_query))

