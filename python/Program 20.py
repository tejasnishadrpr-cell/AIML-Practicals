# Practical 20: Bayesian Network Burglary-Alarm joint probability
P_B=.001; P_E=.002
alarm={(True,True):.95,(True,False):.94,(False,True):.29,(False,False):.001}
john={True:.90,False:.05}; mary={True:.70,False:.01}
def joint(b,e,a,j,m):
    pb=P_B if b else 1-P_B; pe=P_E if e else 1-P_E
    pa=alarm[(b,e)] if a else 1-alarm[(b,e)]
    pj=john[a] if j else 1-john[a]; pm=mary[a] if m else 1-mary[a]
    return pb*pe*pa*pj*pm
print("P20 Joint probability:",round(joint(True,False,True,True,True),8))
