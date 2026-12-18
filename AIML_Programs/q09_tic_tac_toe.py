# Question 9 - Tic-Tac-Toe (Player vs Player / Player vs Machine)

# Board is a list of 9 cells (positions 1-9), all empty at the start
b = [" "] * 9

# Menu to choose the game mode
print("1. Player vs Player")
print("2. Player vs Machine")
mode = int(input("Choose: "))

# "X" always starts
p = "X"

while True:
    # Print the board as three rows
    print(b[0:3])
    print(b[3:6])
    print(b[6:9])

    # Human move: both players in mode 1, only X in mode 2
    if mode == 1 or p == "X":
        n = int(input(p + " enter position (1-9): ")) - 1  # convert to 0-based index
    else:
        # Machine move: simply picks the first empty cell
        n = b.index(" ")
        print("Machine:", n + 1)

    # Reject the move if the cell is already taken and ask again
    if b[n] != " ":
        print("Already filled!")
        continue

    # Place the current player's symbol on the board
    b[n] = p

    # Check all 8 winning lines: 3 rows, 3 columns, 2 diagonals
    if (b[0] == b[1] == b[2] == p or
        b[3] == b[4] == b[5] == p or
        b[6] == b[7] == b[8] == p or
        b[0] == b[3] == b[6] == p or
        b[1] == b[4] == b[7] == p or
        b[2] == b[5] == b[8] == p or
        b[0] == b[4] == b[8] == p or
        b[2] == b[4] == b[6] == p):
        print(p, "Wins!")
        break

    # If no empty cells are left and nobody won, it's a draw
    if " " not in b:
        print("Draw!")
        break

    # Switch turn to the other player
    p = "O" if p == "X" else "X"
