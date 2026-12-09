def print_board(board):
    print("\n")
    for i in range(0, 9, 3):
        print(f" {board[i]} | {board[i+1]} | {board[i+2]} ")
        if i < 6:
            print("---|---|---")
    print("\n")

def check_winner(board, player):
    win_conditions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8), # Rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8), # Columns
        (0, 4, 8), (2, 4, 6)             # Diagonals
    ]
    return any(board[a] == board[b] == board[c] == player for a, b, c in win_conditions)

def play_tic_tac_toe():
    board = [" " for _ in range(9)]
    current_player = "X"
    
    print("Welcome to Tic-Tac-Toe! Enter positions 1-9:")
    print_board([str(i) for i in range(1, 10)])

    for _ in range(9):
        while True:
            try:
                move = int(input(f"Player {current_player}, enter your move (1-9): ")) - 1
                if 0 <= move <= 8 and board[move] == " ":
                    board[move] = current_player
                    break
                else:
                    print("Invalid move or cell already occupied. Try again.")
            except ValueError:
                print("Please enter a valid number between 1 and 9.")

        print_board(board)

        if check_winner(board, current_player):
            print(f"Player {current_player} wins!")
            return

        current_player = "O" if current_player == "X" else "X"

    print("It's a draw!")

if __name__ == "__main__":
    play_tic_tac_toe()

