# Practical 16: Semantic Network with forward chaining
facts={("Tweety","is_a","Bird"),("Bird","is_a","Animal"),("Bird","can","fly"),("Animal","needs","food")}
def forward_chain(subject,relation,value):
    changed=True
    while changed:
        changed=False
        for x,rel,y in list(facts):
            if rel=="is_a":
                for _,r2,v2 in list(facts):
                    if y==_ and r2 in ("is_a","can","needs"):
                        f=(x,r2,v2)
                        if f not in facts: facts.add(f); changed=True
    return (subject,relation,value) in facts
print("P16 Tweety can fly:",forward_chain("Tweety","can","fly"))
