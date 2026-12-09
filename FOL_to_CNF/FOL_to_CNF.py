import re

def fol_to_cnf(formula):
    print("Original FOL:           ", formula)
    
    # 1. Eliminate Implication (A -> B becomes ~A | B)
    formula = re.sub(r'\(([^()]+)->([^()]+)\)', r'(~\1 | \2)', formula)
    print("1. Eliminate Implication:", formula)
    
    # 2. Move Negation Inwards (De Morgan's & Quantifier negation)
    formula = formula.replace("~∀x", "∃x ~").replace("~∃x", "∀x ~")
    formula = re.sub(r'~\(([^|]+)\|([^)]+)\)', r'(~\1 & ~\2)', formula)
    print("2. Move Negation Inward:", formula)
    
    # 3. Skolemization (Replace existential variables with Skolem constants/functions)
    formula = formula.replace("∃y", "").replace("(y)", "(f(x))")
    print("3. Skolemization:       ", formula)
    
    # 4. Drop Universal Quantifiers
    formula = re.sub(r'∀[a-z]\s*', '', formula)
    print("4. Drop Universal Quant:", formula)
    
    # 5. Distribute OR over AND (if applicable)
    print("5. Final CNF:           ", formula.strip())

if __name__ == "__main__":
    # Example: ∀x (Human(x)->Mortal(x))
    fol_to_cnf("∀x (Human(x)->Mortal(x))")

