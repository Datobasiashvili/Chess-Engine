from constants import (
    KNIGHT,
    KNIGHT_MOVES,
    KING,
    KING_MOVES,
    DIAGONAL_DIRECTIONS,
    SLIDING_DIRECTIONS,
    QUEEN,
    BISHOP,
    ROOK,
    PAWN
)


# TODO: finish is_square_attacked function, several bugs here and no pawn attacks included.
def is_square_attacked(board: list[int], square: int, by_side: int) -> bool:
    rank, file = divmod(square, 8)
    
    # Pawn attacking:
    pawn_capture_rank = rank - by_side
    pawn_capture_files = (-1, 1)
    for capture_file in pawn_capture_files:
        new_file = file + capture_file
        to_sq = pawn_capture_rank * 8 + new_file
        if 0 <= pawn_capture_rank <= 7 and 0 <= new_file <= 7 and board[to_sq] == PAWN * by_side:
            return True
        

    for move in KNIGHT_MOVES:
        new_rank = rank + move[0]
        new_file = file + move[1]
        to_sq = new_rank * 8 + new_file
        if (
            0 <= new_rank <= 7
            and 0 <= new_file <= 7
            and board[to_sq] == KNIGHT * by_side
        ):
            return True

    for move in KING_MOVES:
        new_rank = rank + move[0]
        new_file = file + move[1]
        to_sq = new_rank * 8 + new_file
        if 0 <= new_rank <= 7 and 0 <= new_file <= 7 and board[to_sq] == KING * by_side:
            return True

    for dr, df in DIAGONAL_DIRECTIONS:
        for i in range(1, 8):
            new_rank = rank + dr * i
            new_file = file + df * i
            if not (0 <= new_rank <= 7 and 0 <= new_file <= 7):
                break

            to_sq = new_rank * 8 + new_file
            
            if board[to_sq] == BISHOP * by_side or board[to_sq] == QUEEN * by_side:
                return True
            
            if board[to_sq] != 0:
                break

    for dr, df in SLIDING_DIRECTIONS:
        for i in range(1, 8):
            new_rank = rank + dr * i
            new_file = file + df * i
            if not (0 <= new_rank <= 7 and 0 <= new_file <= 7):
                break

            to_sq = new_rank * 8 + new_file

            if board[to_sq] == ROOK * by_side or board[to_sq] == QUEEN * by_side:
                return True
            
            if board[to_sq] != 0:
                break
    
    
    return False
