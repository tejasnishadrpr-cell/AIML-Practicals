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
