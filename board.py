from constants import SYMBOLS, FILES, RANKS, EMPTY, BACK_RANK, PAWN

# index = rank * 8 + file,
def starting_board() -> list[int]:
    BOARD = [EMPTY] * 64
    
    for file in range(8):
        BOARD[file] = BACK_RANK[file]  
        BOARD[8 + file] = PAWN                 
        BOARD[48 + file] = -PAWN               
        BOARD[56 + file] = -BACK_RANK[file]    
    
    return BOARD

def print_board(board):
    for rank in range(7, -1, -1):
        for file in range(8):
            piece = board[rank * 8 + file]
            if piece > 0:
                symbol = SYMBOLS[piece]
            elif piece == 0:
                symbol = "."
            else:
                symbol = SYMBOLS[abs(piece)].lower()
            print(symbol, end=" ")
        print()
        
        
def square_index(square: str) -> int:
    if len(square) != 2 or square[0] not in FILES or square[1] not in RANKS:
        raise ValueError(f"Invalid square: {square!r}")
    file = FILES.index(square[0])
    rank = RANKS.index(square[1])
    return rank * 8 + file

def square_name(index: int) -> str:
    if not 0 <= index < 64:
        raise ValueError(f"Invalid square index: {index!r}")
    rank, file = divmod(index, 8)
    return FILES[file] + RANKS[rank]


