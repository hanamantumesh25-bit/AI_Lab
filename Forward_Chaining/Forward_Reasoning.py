def forward_chaining(facts, rules, query):
    inferred = set(facts)
    added = True

    while added:
        added = False
        for premises, conclusion in rules:
            # Find substitutions matching premises
            for fact in list(inferred):
                pred, arg = fact.split('(')[0], fact.split('(')[1][:-1]
                if premises[0].startswith(pred + "(x)"):
                    # Check if all premises hold for this substitution 'arg'
                    if all(p.replace('(x)', f'({arg})') in inferred for p in premises):
                        new_fact = conclusion.replace('(x)', f'({arg})')
                        if new_fact not in inferred:
                            inferred.add(new_fact)
                            print(f"Inferred: {new_fact}")
                            added = True
                            if new_fact == query:
                                return True
    return query in inferred

if __name__ == "__main__":
    facts = ["American(West)", "Missile(M1)", "Owns(Nono, M1)", "Enemy(Nono, America)"]
    # Simplified single-variable rules for demonstration
    rules = [
        (["Missile(x)"], "Weapon(x)"),
        (["Enemy(x, America)"], "Hostile(x)"),
        (["American(x)"], "Criminal(x)") # Simplified rule chain
    ]
    
    print("Query 'Criminal(West)' proved:", forward_chaining(facts, rules, "Criminal(West)"))
    
