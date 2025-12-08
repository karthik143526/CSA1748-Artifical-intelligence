board=[0]*8
def safe(row,col):
    for r in range(row):
        c=board[r]
        if c==col or abs(c-col)==abs(r-row):
            return False
        
    return True
def solve(row):
    if row==8:
        return True
    for col in range(8):
        if safe(row,col):
            board[row]=col
            if solve(row+1):
                return True
    return False
solve(0)
for r in range(8):
    row=["Q" if board[r]==c else "." for c in range(8)]
    print(" ".join(row))