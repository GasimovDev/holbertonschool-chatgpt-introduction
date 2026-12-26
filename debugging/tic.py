#!/usr/bin/python3
def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 5)

def check_winner(board):
    for row in board:
        if row.count(row[0]) == len(row) and row[0] != " ":
            return True

    for col in range(len(board[0])):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != " ":
            return True

    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != " ":
        return True

    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != " ":
        return True

    return False

def is_board_full(board):
    return all(cell != " " for row in board for cell in row)

def get_coordinate(name, player):
    # Keep asking until the player enters 0, 1, or 2
    while True:
        try:
            value = int(input("Enter " + name + " (0, 1, or 2) for player " + player + ": "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if value in (0, 1, 2):
            return value
        print("Out of range. Please enter 0, 1, or 2.")

def tic_tac_toe():
    board = [[" "]*3 for _ in range(3)]
    player = "X"
    while True:
        print_board(board)
        row = get_coordinate("row", player)
        col = get_coordinate("column", player)
        if board[row][col] != " ":
            print("That spot is already taken! Try again.")
            continue

        board[row][col] = player

        if check_winner(board):
            print_board(board)
            print("Player " + player + " wins!")
            break
        if is_board_full(board):
            print_board(board)
            print("It's a draw!")
            break

        if player == "X":
            player = "O"
        else:
            player = "X"

if __name__ == "__main__":
    tic_tac_toe()
