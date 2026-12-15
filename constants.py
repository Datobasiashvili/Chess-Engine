FILES = "abcdefgh"
RANKS = "12345678"

WHITE = 1
BLACK = -1

EMPTY = 0
PAWN, KNIGHT, BISHOP, ROOK, QUEEN, KING = 1, 2, 3, 4, 5, 6

BACK_RANK = [ROOK, KNIGHT, BISHOP, QUEEN, KING, BISHOP, KNIGHT, ROOK]

SYMBOLS = {
    PAWN: "P",
    KNIGHT: "N",
    BISHOP: "B",
    ROOK: "R",
    QUEEN: "Q",
    KING: "K" 
}

LETTER_TO_PIECE = {
    "P": PAWN,
    "p": -PAWN,
    "N": KNIGHT,
    "n": -KNIGHT,
    "B": BISHOP,
    "b": -BISHOP,
    "R": ROOK,
    "r": -ROOK,
    "Q": QUEEN,
    "q": -QUEEN,
    "K": KING,
    "k": -KING
}


# validator constants
VALID_CASTLING_RIGHTS: set[str] = {
    "KQkq", "KQk", "KQq", "KQ",
    "Kkq", "Kk", "Kq", "K",
    "Qkq", "Qk", "Qq", "Q",
    "kq", "k", "q", "-",
}



# moves
KNIGHT_MOVES = [(2, 1), (1, 2), (-1, 2), (-2, 1), (-2, -1), (-1, -2), (1, -2), (2, -1)]

KING_MOVES = [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)]