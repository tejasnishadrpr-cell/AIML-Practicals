# Practical 18: IF-THEN expert system for car fault diagnosis
def diagnose(symptoms):
    rules=[({"no_start","dim_lights"},"Weak battery"),
           ({"no_start","clicking"},"Battery or starter issue"),
           ({"overheating","low_coolant"},"Low coolant"),
           ({"stalling","low_fuel"},"Low fuel")]
    matched=[answer for conditions,answer in rules if conditions<=symptoms]
    return matched or ["No rule matched; consult a mechanic"]
print("P18 Diagnosis:",diagnose({"no_start","dim_lights"}))
