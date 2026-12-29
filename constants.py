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

UCI_PROMOTIONS = {
    "q": WHITE_QUEEN,
    "r": WHITE_ROOK,
    "b": WHITE_BISHOP,
    "n": WHITE_KNIGHT,
}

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

LETTER_TO_PIECE = {}

for key, value in SYMBOLS.items():
    LETTER_TO_PIECE[value] = key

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

# validator constants
VALID_CASTLING_RIGHTS: set[str] = {
    "KQkq", "KQk", "KQq", "KQ",
    "Kkq", "Kk", "Kq", "K",
    "Qkq", "Qk", "Qq", "Q",
    "kq", "k", "q", "-",
}


CASTLING_SQUARES = {0: "Q", 4: "KQ", 7: "K", 56: "q", 60: "kq", 63: "k"}


# legal moves
KNIGHT_MOVES = [(2, 1), (1, 2), (-1, 2), (-2, 1), (-2, -1), (-1, -2), (1, -2), (2, -1)]

KING_MOVES = [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)]

# directions for sliding pieces (rook, queen) and diagonal moves (bishop, queen)
DIAGONAL_DIRECTIONS = [(1, 1), (-1, 1), (-1, -1), (1, -1)]

SLIDING_DIRECTIONS = [(1, 0), (0, 1), (-1, 0), (0, -1)]


# Piece-square tables for mid game:
KNIGHT_MG_TABLE = [
    -50,-40,-30,-30,-30,-30,-40,-50,
    -40,-20,  0,  0,  0,  0,-20,-40,
    -30,  0, 10, 15, 15, 10,  0,-30,
    -30,  5, 15, 20, 20, 15,  5,-30,
    -30,  0, 15, 20, 20, 15,  0,-30,
    -30,  5, 10, 15, 15, 10,  5,-30,
    -40,-20,  0,  5,  5,  0,-20,-40,
    -50,-40,-30,-30,-30,-30,-40,-50,
    ]   

PAWN_MG_TABLE = [
    0,  0,  0,  0,  0,  0,  0,  0,
    50, 50, 50, 50, 50, 50, 50, 50,
    10, 10, 20, 30, 30, 20, 10, 10,
    5,  5, 10, 25, 25, 10,  5,  5,
    0,  0,  0, 20, 20,  0,  0,  0,
    5, -5,-10,  0,  0,-10, -5,  5,
    5, 10, 10,-20,-20, 10, 10,  5,
    0,  0,  0,  0,  0,  0,  0,  0
]

BISHOP_MG_TABLE = [
    -20,-10,-10,-10,-10,-10,-10,-20,
    -10,  0,  0,  0,  0,  0,  0,-10,
    -10,  0,  5, 10, 10,  5,  0,-10,
    -10,  5,  5, 10, 10,  5,  5,-10,
    -10,  0, 10, 10, 10, 10,  0,-10,
    -10, 10, 10, 10, 10, 10, 10,-10,
    -10,  5,  0,  0,  0,  0,  5,-10,
    -20,-10,-10,-10,-10,-10,-10,-20,
]

ROOK_MG_TABLE = [
    0,  0,  0,  0,  0,  0,  0,  0,
  5, 10, 10, 10, 10, 10, 10,  5,
 -5,  0,  0,  0,  0,  0,  0, -5,
 -5,  0,  0,  0,  0,  0,  0, -5,
 -5,  0,  0,  0,  0,  0,  0, -5,
 -5,  0,  0,  0,  0,  0,  0, -5,
 -5,  0,  0,  0,  0,  0,  0, -5,
  0,  0,  0,  5,  5,  0,  0,  0
]

QUEEN_MG_TABLE = [
    -20,-10,-10, -5, -5,-10,-10,-20,
-10,  0,  0,  0,  0,  0,  0,-10,
-10,  0,  5,  5,  5,  5,  0,-10,
 -5,  0,  5,  5,  5,  5,  0, -5,
  0,  0,  5,  5,  5,  5,  0, -5,
-10,  5,  5,  5,  5,  5,  0,-10,
-10,  0,  5,  0,  0,  0,  0,-10,
-20,-10,-10, -5, -5,-10,-10,-20
]

KING_MG_TABLE = [
    -30,-40,-40,-50,-50,-40,-40,-30,
-30,-40,-40,-50,-50,-40,-40,-30,
-30,-40,-40,-50,-50,-40,-40,-30,
-30,-40,-40,-50,-50,-40,-40,-30,
-20,-30,-30,-40,-40,-30,-30,-20,
-10,-20,-20,-20,-20,-20,-20,-10,
 20, 20,  0,  0,  0,  0, 20, 20,
 20, 30, 10,  0,  0, 10, 30, 20
]




# piece-squre tables for end game
PAWN_EG_TABLE = [
      0,   0,   0,   0,   0,   0,   0,   0,  # rank 8 (promotion)
     80,  80,  80,  80,  80,  80,  80,  80,  # rank 7
     50,  50,  50,  50,  50,  50,  50,  50,  # rank 6
     30,  30,  30,  30,  30,  30,  30,  30,  # rank 5
     20,  20,  20,  20,  20,  20,  20,  20,  # rank 4
     10,  10,  10,  10,  10,  10,  10,  10,  # rank 3
     10,  10,  10,  10,  10,  10,  10,  10,  # rank 2
      0,   0,   0,   0,   0,   0,   0,   0,  # rank 1
]

KNIGHT_EG_TABLE = [
    -50, -40, -30, -30, -30, -30, -40, -50,
    -40, -20,   0,   0,   0,   0, -20, -40,
    -30,   0,  10,  15,  15,  10,   0, -30,
    -30,   5,  15,  20,  20,  15,   5, -30,
    -30,   0,  15,  20,  20,  15,   0, -30,
    -30,   5,  10,  15,  15,  10,   5, -30,
    -40, -20,   0,   5,   5,   0, -20, -40,
    -50, -40, -30, -30, -30, -30, -40, -50,
]

BISHOP_EG_TABLE = [
    -20, -10, -10, -10, -10, -10, -10, -20,
    -10,   0,   0,   0,   0,   0,   0, -10,
    -10,   0,   5,  10,  10,   5,   0, -10,
    -10,   5,   5,  10,  10,   5,   5, -10,
    -10,   0,  10,  10,  10,  10,   0, -10,
    -10,  10,  10,  10,  10,  10,  10, -10,
    -10,   5,   0,   0,   0,   0,   5, -10,
    -20, -10, -10, -10, -10, -10, -10, -20,
]

ROOK_EG_TABLE = [
      0,   0,   0,   0,   0,   0,   0,   0,
      5,  10,  10,  10,  10,  10,  10,   5,
     -5,   0,   0,   0,   0,   0,   0,  -5,
     -5,   0,   0,   0,   0,   0,   0,  -5,
     -5,   0,   0,   0,   0,   0,   0,  -5,
     -5,   0,   0,   0,   0,   0,   0,  -5,
     -5,   0,   0,   0,   0,   0,   0,  -5,
      0,   0,   0,   5,   5,   0,   0,   0,
]

QUEEN_EG_TABLE = [
    -20, -10, -10,  -5,  -5, -10, -10, -20,
    -10,   0,   0,   0,   0,   0,   0, -10,
    -10,   0,   5,   5,   5,   5,   0, -10,
     -5,   0,   5,   5,   5,   5,   0,  -5,
      0,   0,   5,   5,   5,   5,   0,  -5,
    -10,   5,   5,   5,   5,   5,   0, -10,
    -10,   0,   5,   0,   0,   0,   0, -10,
    -20, -10, -10,  -5,  -5, -10, -10, -20,
]

KING_EG_TABLE = [
    -50, -40, -30, -20, -20, -30, -40, -50,
    -30, -20, -10,   0,   0, -10, -20, -30,
    -30, -10,  20,  30,  30,  20, -10, -30,
    -30, -10,  30,  40,  40,  30, -10, -30,
    -30, -10,  30,  40,  40,  30, -10, -30,
    -30, -10,  20,  30,  30,  20, -10, -30,
    -30, -30,   0,   0,   0,   0, -30, -30,
    -50, -30, -30, -30, -30, -30, -30, -50,
]


MG_TABLE = {
    PAWN: PAWN_MG_TABLE,
    KNIGHT: KNIGHT_MG_TABLE,
    BISHOP: BISHOP_MG_TABLE,
    ROOK: ROOK_MG_TABLE,
    QUEEN: QUEEN_MG_TABLE,
    KING: KING_MG_TABLE
}

EG_TABLE = {
    PAWN: PAWN_EG_TABLE,
    KNIGHT: KNIGHT_EG_TABLE,
    BISHOP: BISHOP_EG_TABLE,
    ROOK: ROOK_EG_TABLE,
    QUEEN: QUEEN_EG_TABLE,
    KING: KING_EG_TABLE
}


# for game phase
PIECE_WEIGHTS = {
    KNIGHT: 1,
    BISHOP: 1,
    ROOK: 2,
    QUEEN: 4
}

