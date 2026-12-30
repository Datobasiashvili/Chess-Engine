from movegen import generate_legal_moves
from position import Position

# TODO: bug, perft(position, 2) should return 400 and it now returns 420. Bug must be in generate_legal_moves, maybe it's enpassant, maybe it's the castling moves.
def perft(position: Position, depth):
    if depth == 0:
        return 1
    total = 0
    legal_moves = generate_legal_moves(position)
    for move in legal_moves:
        position.make_move(move)
        total += perft(position, depth - 1)
        position.unmake_move()
    return total


        
        
    