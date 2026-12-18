from board import print_board, square_index, square_name, starting_board

from fen import parse_fen, position_to_fen, _to_placement, _parse_placement
from move import Move
from movegen import generate_knight_moves, generate_pseudo_legal_moves, generate_bishop_moves, generate_sliding_moves, generate_queen_moves, generate_pawn_moves


# print(print_board(starting_board()))
# print_board(parse_fen("rnbqkbnr/pp1ppppp/8/2p5/4P3/5N2/PPPP1PPP/RNBQKB1R b KQkq - 1 2"))
    
        
# print(generate_queen_moves(
#     curr_position.get_board(),
#     square_index("d5")
# ))
    
    
# pseudo_legal_moves = generate_pseudo_legal_moves(
#     curr_position.get_board(),
#     curr_position.get_side_to_move()
# )
# print(pseudo_legal_moves)
    
    
curr_position = parse_fen("rnbqkbnr/ppp1pppp/8/8/3pP3/8/PPPP1PPP/RNBQKBNR b KQkq e3 0 3")
print_board(curr_position.get_board())

print('\n')

# print(position_to_fen(curr_position))

print(generate_pawn_moves(
    curr_position.get_board(),
    square_index("d4"),
    -1,
    square_index("e3")
))


# print(generate_pseudo_legal_moves(
#     curr_position.get_board(),
#     curr_position.get_side_to_move()
# ))