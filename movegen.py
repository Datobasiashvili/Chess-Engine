from move import Move
from constants import KNIGHT, KNIGHT_MOVES, KING, KING_MOVES, WHITE, BLACK
from board import square_name



def generate_knight_moves(board: list[int], pos: int) -> list[Move]:
    if abs(board[pos]) != KNIGHT:
        raise ValueError(f"There is no knight on square: {square_name(pos)!r}")
        
    return generate_step_moves(board, pos, KNIGHT_MOVES)
    
        
def generate_king_moves(board: list[int], pos: int) -> list[Move]:
    if abs(board[pos]) != KING:
        raise ValueError(f"There is no king on square: {square_name(pos)!r}")
    
    return generate_step_moves(board, pos, KING_MOVES)
       
       

piece_to_func = {
    KNIGHT: generate_knight_moves,
    KING: generate_king_moves,
}                    
                    
def generate_pseudo_legal_moves(board: list[int], side_to_move: int) -> list[Move]:
    moves_for_side = []
    for sq, piece in enumerate(board):
        # emtpy square or enemy's piece 
        if piece * side_to_move <= 0:
            continue  
        generator = piece_to_func.get(abs(piece))
        if generator is None:
            continue  
        moves_for_side.extend(generator(board, sq))
    return moves_for_side
                    
                    
# helper function
def generate_step_moves(board: list[int], pos: int, deltas: list[tuple]):
    rank, file = divmod(pos, 8)
    moves = []
    for move in deltas:
        new_rank = rank + move[0]
        new_file = file + move[1]
        to_sq = new_rank * 8 + new_file
        if 0 <= new_rank <= 7 and 0 <= new_file <= 7 and board[pos] * board[to_sq] <= 0:
            moves.append(Move(pos, to_sq))
            
    return moves


