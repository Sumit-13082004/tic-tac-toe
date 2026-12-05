"""Board state and game rules. No printing or input here."""

PLAYERS = ("X", "O")

WIN_LINES = [
    [0, 1, 2],  # Row 1
    [3, 4, 5],  # Row 2
    [6, 7, 8],  # Row 3
    [0, 3, 6],  # Column 1
    [1, 4, 7],  # Column 2
    [2, 5, 8],  # Column 3
    [0, 4, 8],  # Diagonal
    [2, 4, 6]   # Diagonal
]


def new_board():
    return [str(i) for i in range(1, 10)]


def is_free(board, index):
    return board[index] not in PLAYERS


def place(board, index, mark):
    board[index] = mark


def winner(board):
    # Returns the winning mark ("X" or "O"), or None if nobody has won yet
    for a, b, c in WIN_LINES:
        if board[a] == board[b] == board[c] in PLAYERS:
            return board[a]
    return None


def is_full(board):
    return all(cell in PLAYERS for cell in board)
