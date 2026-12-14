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
