"""Everything that writes to the terminal."""

import os


def clear_screen():
    # Uses 'cls' for Windows ('nt') and 'clear' for macOS/Linux
    os.system('cls' if os.name == 'nt' else 'clear')


def print_board(board):
    print("\n")
    for i in range(0, 9, 3):
        print(" | ".join(board[i : i + 3]))
        print("-" * 9)
    print("\n")


def print_message(text):
    print(text)
