from collections import deque
def is_safe(m, c):
    if m < 0 or c < 0 or m > 3 or c > 3:
        return False
    if (m > 0 and m < c):
        return False
    if (3 - m > 0 and (3 - m) < (3 - c)):
        return False
    return True
def solve():
    start = (3, 3, 1)    
    goal = (0, 0, 0)
    queue = deque()
    queue.append(start)
    parent = {start: None}
    moves = [(1, 0), (0, 1), (2, 0), (0, 2), (1, 1)]
    while queue:
        state = queue.popleft()
        if state == goal:
            break
        m, c, boat = state
        for mm, cc in moves:
            if boat == 1: 
                new_state = (m - mm, c - cc, 0)
            else:          
                new_state = (m + mm, c + cc, 1)
            if is_safe(new_state[0], new_state[1]) and new_state not in parent:
                parent[new_state] = state
                queue.append(new_state)
    path = []
    s = goal
    while s:
        path.append(s)
        s = parent[s]
    path.reverse()
    print("Solution Path:")
    for p in path:
        print(p)
solve()
