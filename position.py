class Position():
    def __init__(self, board, side_to_move, castling_rights, en_passant, halfmove_clock, fullmove_number):
        self.board = board
        self.side_to_move = side_to_move
        self.castling_rights = castling_rights
        self.en_passant = en_passant
        self.halfmove_clock = halfmove_clock
        self.fullmove_number = fullmove_number
        
    def get_board(self):
        return self.board
    
    def get_side_to_move(self):
        return self.side_to_move
    
    