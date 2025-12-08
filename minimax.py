
leaf_values = [3, 5, 2,7]

level = "MAX"

best_value = None

for value in leaf_values:
    if best_value is None:
        best_value = value
    else:
        if level == "MAX":
            best_value = max(best_value, value)
        else:
            best_value = min(best_value, value)

print("Best value selected by Minimax:", best_value)
