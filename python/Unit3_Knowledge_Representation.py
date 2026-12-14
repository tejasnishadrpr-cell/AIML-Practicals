# Unit 3: Knowledge Representation and Reasoning | Practicals 13-18

# Practical 13: Blocks World state validation
def valid_state(state):
    blocks=set(state)
    for b,s in state.items():
        if s!="table" and s not in blocks: return False
        if b==s: return False
    for b in blocks:
        seen=set(); cur=b
        while cur!="table":
            if cur in seen: return False
            seen.add(cur); cur=state.get(cur,"table")
    return True
print("P13 Valid blocks state:",valid_state({"A":"table","B":"A","C":"table"}))

# Practical 14: University Course Advisory
courses={"AI":{"ai","python","math"},"Data Science":{"data","python","statistics"},
         "Cybersecurity":{"security","networking","linux"},"Robotics":{"robotics","automation","python"}}
def recommend(interests,skills):
    profile=interests|skills
    return sorted(((c,len(profile&t)) for c,t in courses.items() if profile&t),key=lambda x:x[1],reverse=True)
print("P14 Recommendations:",recommend({"ai","data"},{"python","math"}))

# Practical 15: Resolution Principle (propositional clauses)
def resolve(c1,c2):
    for lit in c1:
        comp=lit[1:] if lit.startswith("~") else "~"+lit
        if comp in c2: return (c1-{lit})|(c2-{comp})
    return None
r=resolve({"A"},{"~A","B"})
print("P15 Resolvent:",r,"; contradiction:",resolve(r,{"~B"}))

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

# Practical 17: Rule-based eligibility checker (illustrative rules)
def check_eligibility(age):
    return {"Voting":age>=18,"Private driving":age>=18,"General employment":age>=18}
print("P17 Eligibility at age 20:",check_eligibility(20))

# Practical 18: IF-THEN expert system for car fault diagnosis
def diagnose(symptoms):
    rules=[({"no_start","dim_lights"},"Weak battery"),
           ({"no_start","clicking"},"Battery or starter issue"),
           ({"overheating","low_coolant"},"Low coolant"),
           ({"stalling","low_fuel"},"Low fuel")]
    matched=[answer for conditions,answer in rules if conditions<=symptoms]
    return matched or ["No rule matched; consult a mechanic"]
print("P18 Diagnosis:",diagnose({"no_start","dim_lights"}))
