# Practical 22: Weather prediction with simple probability weights
def weather(humidity,temp):
    p=.60 if humidity>=80 else (.30 if humidity>=60 else 0)
    if temp<=22: p+=.20
    if temp>=32: p-=.15
    p=max(0,min(1,p))
    return ("Rain likely" if p>=.5 else "Rain unlikely",round(p,2))
print("P22 Weather:",weather(85,20))
