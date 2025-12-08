def alphabeta(node, depth, alpha, beta, maximizing, values):
    if depth == 0 or node >= len(values):
        return values[node]

    if maximizing:
        best = -999
        for child in [2*node+1, 2*node+2]:
            best = max(best, alphabeta(child, depth-1, alpha, beta, False, values))
            alpha = max(alpha, best)
            if beta <= alpha:    
                break
        return best
    else:
        best = 999
        for child in [2*node+1, 2*node+2]:
            best = min(best, alphabeta(child, depth-1, alpha, beta, True, values))
            beta = min(beta, best)
            if beta <= alpha:
                break
        return best
values = [0, 3, 5, 6, 9, 1, 2]
result = alphabeta(0, 2, -999, 999, True, values)
print("Best value:", result)