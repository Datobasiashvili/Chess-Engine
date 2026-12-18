class Position:
    def __init__(
        self,
        board: list[int],
        side_to_move: int,
        castling_rights: str,
        en_passant_square: int | None,
        halfmove_clock: int,
        fullmove_number: int,
    ):
        self.board = board
        self.side_to_move = side_to_move
        self.castling_rights = castling_rights
        self.en_passant_square = en_passant_square
        self.halfmove_clock = halfmove_clock
        self.fullmove_number = fullmove_number

    def get_board(self):
        return self.board

    def get_side_to_move(self):
        return self.side_to_move
