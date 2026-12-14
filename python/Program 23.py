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
