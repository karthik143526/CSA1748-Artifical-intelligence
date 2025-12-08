# Ultra Simple Tic Tac Toe (No Recursion)

board = [" "] * 9
player = "X"

while True:
    print("\n", board[0], "|", board[1], "|", board[2])
    print("-----------")
    print("", board[3], "|", board[4], "|", board[5])
    print("-----------")
    print("", board[6], "|", board[7], "|", board[8])

    pos = int(input(f"\nPlayer {player}, enter position (1-9): ")) - 1

    if board[pos] != " ":
        print("Place already taken! Try again.")
        continue

    board[pos] = player

    # Win checking (very simple)
    wins = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]

    for a,b,c in wins:
        if board[a] == board[b] == board[c] != " ":
            print("\nPlayer", player, "WINS!")
            exit()

    # Draw check
    if " " not in board:
        print("\nIt's a DRAW!")
        exit()

    # Switch player
    player = "O" if player == "X" else "X"
