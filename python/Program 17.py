# Practical 17: Rule-based eligibility checker (illustrative rules)
def check_eligibility(age):
    return {"Voting":age>=18,"Private driving":age>=18,"General employment":age>=18}
print("P17 Eligibility at age 20:",check_eligibility(20))
