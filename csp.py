colors = ["Red", "Green", "Blue"]

# Adjacent regions (constraints)
adjacent = {
    "A": ["B", "C"],
    "B": ["A", "C", "D"],
    "C": ["A", "B", "D"],
    "D": ["B", "C"]
}

# Solution dictionary
solution = {}

# Try all colors for A
for a in colors:

    # Try all colors for B
    for b in colors:
        if b == a:  # A and B cannot have same color
            continue

        # Try all colors for C
        for c in colors:
            if c == a or c == b:
                continue

            # Try all colors for D
            for d in colors:
                if d == b or d == c:
                    continue

                # Found valid coloring
                solution = {"A": a, "B": b, "C": c, "D": d}

                print("Solution:", solution)
                exit()
