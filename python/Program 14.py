# Practical 14: University Course Advisory
courses={"AI":{"ai","python","math"},"Data Science":{"data","python","statistics"},
         "Cybersecurity":{"security","networking","linux"},"Robotics":{"robotics","automation","python"}}
def recommend(interests,skills):
    profile=interests|skills
    return sorted(((c,len(profile&t)) for c,t in courses.items() if profile&t),key=lambda x:x[1],reverse=True)
print("P14 Recommendations:",recommend({"ai","data"},{"python","math"}))
