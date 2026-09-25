def print_board(board):
    """Renders the current state of the game board."""
    print(f"\n {board[0]} | {board[1]} | {board[2]} ")
    print("---|---|---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---|---|---")
    print(f" {board[6]} | {board[7]} | {board[8]} \n")


def check_winner(board, player):
    """Checks all horizontal, vertical, and diagonal winning combinations."""
    win_conditions = [[0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows, [1, 4, 7], [2, 5, 8],  # Columns, [2, 4, 6]              # Diagonals
    ]
    for condition in win_conditions:
        if board[condition[0]] == board[condition[1]] == board[condition[2]] == player:
            return True
    return False


def play_game():
    # Represent positions 1-9 using a list indexed 0-8
    board = [str(i + 1) for i in range(9)]
    current_player = "X"
    moves = 0

    print("--- Welcome to Tic-Tac-Toe ---")
    print("To make a move, enter the number matching the space on the board.")

    while moves < 9:
        print_board(board)
        
        try:
            choice = int(input(f"Player {current_player}, choose a spot (1-9): ")) - 1
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 9.")
            continue

        # Validate player selection
        if choice < 0 or choice > 8 or board[choice] in ["X", "O"]:
            print("That spot is invalid or already taken. Try again.")
            continue

        # Place the player's mark
        board[choice] = current_player
        moves += 1

        # Check for victory
        if check_winner(board, current_player):
            print_board(board)
            print(f"🎉 Player {current_player} wins the game! 🎉")
            return

        # Alternate turns
        current_player = "O" if current_player == "X" else "X"

    print_board(board)
    print("It's a tie! ")


if __name__ == "__main__":
    play_game()
