# Practical 21: Confidence factor combination
def combine_cf(a,b): return a+b*(1-a) # positive CF values
print("P21 Combined confidence:",round(combine_cf(.7,.6),3))
