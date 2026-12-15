from board import print_board, square_index, square_name, starting_board

from fen import parse_fen
from move import Move
from movegen import generate_knight_moves, generate_pseudo_legal_moves


if __name__ == "__main__":
    # print(print_board(starting_board()))
    # print_board(parse_fen("rnbqkbnr/pp1ppppp/8/2p5/4P3/5N2/PPPP1PPP/RNBQKB1R b KQkq - 1 2"))
    
    
    curr_position = parse_fen("rnbqkbnr/pp1ppppp/8/2p5/4P3/5N2/PPPP1PPP/RNBQKB1R b KQkq - 1 2")
    print_board(curr_position.get_board())
    
    print("\n")
    # print(generate_knight_moves(curr_position.get_board(), square_index("f3")))
    
    pseudo_legal_moves = generate_pseudo_legal_moves(
        curr_position.get_board(),
        curr_position.get_side_to_move()
    )
    print(pseudo_legal_moves)
    