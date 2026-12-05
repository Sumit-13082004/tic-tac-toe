"""The turn loop: ties the board, the display and player input together."""

from tic_tac_toe_2.board import PLAYERS, is_free, is_full, new_board, place, winner, is_draw
from tic_tac_toe_2.display import clear_screen, print_board, print_message


def parse_move(text):
    # Returns a 0-based board index for input "1".."9", or None if the input is invalid
    if not text.isdigit() or not (1 <= int(text) <= 9):
        return None
    return int(text) - 1


def play():
    board = new_board()
    current_player = 0

    print_message("Welcome to Tic-Tac-Toe! Pick a number (1-9) to place your mark.")

    while not is_full(board):
        # Clear the screen before printing the board for a cleaner look
        clear_screen()

        print_board(board)
        mark = PLAYERS[current_player]
        index = parse_move(input(f"Player {mark}, enter your move (1-9): "))

        if index is None:
            print_message("Invalid input. Please enter a number between 1 and 9.")
            continue

        if not is_free(board, index):
            print_message("That position is already taken.")
            continue

        place(board, index, mark)

        if winner(board) == mark:
            print_board(board)
            print_message(f"Player {mark} wins!")
            return

        if is_draw(board):
            print_board(board)
            print_message("It's a draw!")
            return
        # Switch turns
        current_player = current_player ^ 1  # Toggle between 0 and 1

    print_board(board)
    print_message("It's a draw!")
