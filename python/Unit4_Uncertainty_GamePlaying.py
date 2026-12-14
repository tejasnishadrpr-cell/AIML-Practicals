# Unit 4: Reasoning Under Uncertainty and Game Playing | Practicals 19-24

# Practical 19: Bayes' theorem diagnostic example
def posterior(prior,sensitivity,false_positive):
    return sensitivity*prior/(sensitivity*prior+false_positive*(1-prior))
print("P19 Posterior:",round(posterior(.01,.90,.05),4))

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

# Practical 21: Confidence factor combination
def combine_cf(a,b): return a+b*(1-a) # positive CF values
print("P21 Combined confidence:",round(combine_cf(.7,.6),3))

# Practical 22: Weather prediction with simple probability weights
def weather(humidity,temp):
    p=.60 if humidity>=80 else (.30 if humidity>=60 else 0)
    if temp<=22: p+=.20
    if temp>=32: p-=.15
    p=max(0,min(1,p))
    return ("Rain likely" if p>=.5 else "Rain unlikely",round(p,2))
print("P22 Weather:",weather(85,20))

# Practical 23: Tic-Tac-Toe Min-Max agent
def winner(b):
    lines=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for i,j,k in lines:
        if b[i]==b[j]==b[k] and b[i]!=" ": return b[i]
def minimax(b,maximizing):
    w=winner(b)
    if w=="X": return 1
    if w=="O": return -1
    if " " not in b: return 0
    best=-999 if maximizing else 999
    for i in range(9):
        if b[i]==" ":
            b[i]="X" if maximizing else "O"
            score=minimax(b,not maximizing); b[i]=" "
            best=max(best,score) if maximizing else min(best,score)
    return best
def best_move(b,player="X"):
    best=-999 if player=="X" else 999; move=None
    for i in range(9):
        if b[i]==" ":
            b[i]=player; score=minimax(b,player=="O"); b[i]=" "
            if (player=="X" and score>best) or (player=="O" and score<best): best,move=score,i
    return move
board=["X","O","X","O","X"," "," "," ","O"]
print("P23 Best move index for X:",best_move(board))

# Practical 24: Alpha-Beta Pruning on sample tree
def alphabeta(node,depth,alpha,beta,maximizing,count):
    count[0]+=1
    if depth==0 or isinstance(node,int): return node
    if maximizing:
        value=-float("inf")
        for child in node:
            value=max(value,alphabeta(child,depth-1,alpha,beta,False,count))
            alpha=max(alpha,value)
            if alpha>=beta: break
        return value
    value=float("inf")
    for child in node:
        value=min(value,alphabeta(child,depth-1,alpha,beta,True,count))
        beta=min(beta,value)
        if alpha>=beta: break
    return value
tree=[[3,5,6],[2,9,1],[4,7,8]]; visited=[0]
print("P24 Optimal value:",alphabeta(tree,2,-float("inf"),float("inf"),True,visited))
print("Nodes visited:",visited[0])
