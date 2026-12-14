# Practical 15: Resolution Principle (propositional clauses)
def resolve(c1,c2):
    for lit in c1:
        comp=lit[1:] if lit.startswith("~") else "~"+lit
        if comp in c2: return (c1-{lit})|(c2-{comp})
    return None
r=resolve({"A"},{"~A","B"})
print("P15 Resolvent:",r,"; contradiction:",resolve(r,{"~B"}))
