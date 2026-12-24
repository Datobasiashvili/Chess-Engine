FILES = "abcdefgh"
RANKS = "12345678"

WHITE = 1
BLACK = -1

INITIAL_PAWN_RANKS = {
    WHITE: 1,
    BLACK: 6
}

PROMOTION_RANKS = {
    WHITE: 7,
    BLACK: 0
}

EMPTY = 0

PAWN = 1
KNIGHT = 2
BISHOP = 3
ROOK = 4
QUEEN = 5
KING = 6

PROMOTION_PIECES = (KNIGHT, BISHOP, ROOK, QUEEN)

WHITE_PAWN = 1
WHITE_KNIGHT = 2
WHITE_BISHOP = 3
WHITE_ROOK = 4
WHITE_QUEEN = 5
WHITE_KING = 6

BLACK_PAWN = -1
BLACK_KNIGHT = -2
BLACK_BISHOP = -3
BLACK_ROOK = -4
BLACK_QUEEN = -5
BLACK_KING = -6

BACK_RANK = [ROOK, KNIGHT, BISHOP, QUEEN, KING, BISHOP, KNIGHT, ROOK]

SYMBOLS = {
    WHITE_PAWN: "P",
    WHITE_KNIGHT: "N",
    WHITE_BISHOP: "B",
    WHITE_ROOK: "R",
    WHITE_QUEEN: "Q",
    WHITE_KING: "K", 
    BLACK_PAWN: "p",
    BLACK_KNIGHT: "n",
    BLACK_BISHOP: "b",
    BLACK_ROOK: "r",
    BLACK_QUEEN: "q",
    BLACK_KING: "k",
    EMPTY: "."
}

PIECE_VALUES = {
    WHITE_PAWN: 100,
    WHITE_KNIGHT: 320,
    WHITE_BISHOP: 330,
    WHITE_ROOK: 500,
    WHITE_QUEEN: 900,
    WHITE_KING: 0,
    BLACK_PAWN: -100,
    BLACK_KNIGHT: -320,
    BLACK_BISHOP: -330,
    BLACK_ROOK: -500,
    BLACK_QUEEN: -900,
    BLACK_KING: 0
}


LETTER_TO_PIECE = {}

for key, value in SYMBOLS.items():
    LETTER_TO_PIECE[value] = key


# validator constants
VALID_CASTLING_RIGHTS: set[str] = {
    "KQkq", "KQk", "KQq", "KQ",
    "Kkq", "Kk", "Kq", "K",
    "Qkq", "Qk", "Qq", "Q",
    "kq", "k", "q", "-",
}



# legal moves
KNIGHT_MOVES = [(2, 1), (1, 2), (-1, 2), (-2, 1), (-2, -1), (-1, -2), (1, -2), (2, -1)]

KING_MOVES = [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)]

# directions for sliding pieces (rook, queen) and diagonal moves (bishop, queen)
DIAGONAL_DIRECTIONS = [(1, 1), (-1, 1), (-1, -1), (1, -1)]

SLIDING_DIRECTIONS = [(1, 0), (0, 1), (-1, 0), (0, -1)]