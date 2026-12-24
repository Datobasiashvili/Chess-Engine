from constants import PIECE_VALUES, WHITE_KNIGHT, BLACK_KNIGHT

knight_square_table = [
        -50,-40,-30,-30,-30,-30,-40,-50,
        -40,-20,  0,  0,  0,  0,-20,-40,
        -30,  0, 10, 15, 15, 10,  0,-30,
        -30,  5, 15, 20, 20, 15,  5,-30,
        -30,  0, 15, 20, 20, 15,  0,-30,
        -30,  5, 10, 15, 15, 10,  5,-30,
        -40,-20,  0,  5,  5,  0,-20,-40,
        -50,-40,-30,-30,-30,-30,-40,-50,
    ]   

# TODO: finish this evaluate function, and copy piece-square tables from chessprogramming.com
# https://chessprogramming.org/Simplified_Evaluation_Function
def evaluate(board: list[int]) -> int:
    score = 0
    for i in range(len(board)):
        piece = board[i]
        if piece != 0:
            score += PIECE_VALUES[piece]
            
        # i ^ 56 is same as (7 - rank) * 8 + file
        # i ^ 56 flips the board.
        if piece == WHITE_KNIGHT:
            score += knight_square_table[i ^ 56]
            
        if piece == BLACK_KNIGHT:
            score -= knight_square_table[i]
        
    return score
    