"""
- initializing the board with numbers 1-9
- printing the board
- manage the player turns
- get player input
- validate the input
- update the board with the player's move
- checking for a winner
- checking for a draw
- switch turns between players
- refreshing the board after each turn
"""

import os

def clear_terminal():
    # Uses 'cls' for Windows ('nt') and 'clear' for macOS/Linux
    os.system('cls' if os.name == 'nt' else 'clear')

def check_winner(board, player):
    win_conditions = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6],
    ]

    for condition in win_conditions:
        for index in condition:
            if board[index] != player:
                break
        else:
            return True
    return False

def print_board(board):
    print("\n")
    for i in range(0, 9, 3):
        print(" | ".join(board[i : i + 3]))
        print("-" * 9)
    print("\n")


def play_game():
    # Initialize the board
    board = [str(i) for i in range(1, 10)]
    players = ["X", "O"]
    current_player = 0
    moves_made = 0

    print("Welcome to Tic-Tac-Toe! Pick a number (1-9) to place your mark.")

    while moves_made < 9:
        # Clear the screen before printing the board for a cleaner look
        clear_terminal()

        print_board(board)
        move = input(f"Player {players[current_player]}, enter your move (1-9): ")

        # Validate input
        if not move.isdigit() or not (1 <= int(move) <= 9):
            print("Invalid input. Please enter a number between 1 and 9.")
            continue

        index = int(move) - 1
        if board[index] in players:
            print("That position is already taken.")
            continue

        # Update the board with the player's move
        board[index] = players[current_player]
        moves_made += 1

        # Check for a winner
        if check_winner(board, players[current_player]):
            print_board(board)
            print(f"Player {players[current_player]} wins!")
            return
        
        # Switch turns
        current_player = current_player ^ 1  # Toggle between 0 and 1

    print_board(board)
    print("It's a draw!")

play_game()