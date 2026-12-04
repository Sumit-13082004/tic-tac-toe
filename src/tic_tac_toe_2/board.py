"""Board state and game rules. No printing or input here."""

PLAYERS = ("X", "O")

WIN_LINES = [
    [0, 1, 2],
    [3, 4, 5],
    [6, 7, 8],
    [0, 3, 6],
    [1, 4, 7],
    [2, 5, 8],
    [0, 4, 8],
    [2, 4, 6],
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
