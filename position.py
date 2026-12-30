from move import Move
from constants import EMPTY, BLACK, PAWN, KING, CASTLING_SQUARES
from typing import NamedTuple


class Undo(NamedTuple):
    move: Move
    captured: int
    castling_rights: str
    en_passant_square: int | None
    halfmove_clock: int
    
    
def castling_rook_squares(king_from: int, king_to: int) -> tuple[int, int]:
    """Return (rook_from, rook_to) for a castling move."""
    if king_to > king_from:                      # kingside
        return king_from + 3, king_from + 1
    return king_from - 4, king_from - 1  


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
        self.history = []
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

    def make_move(self, move: Move):
        board = self.board
        side = self.side_to_move
        piece = board[move.from_sq]
        captured = board[move.to_sq]

        self.history.append(
            Undo(
                move,
                captured,
                self.castling_rights,
                self.en_passant_square,
                self.halfmove_clock,
            )
        )

        is_pawn = abs(piece) == PAWN

        board[move.to_sq] = move.promotion * side if move.promotion else piece
        board[move.from_sq] = EMPTY

    
        if is_pawn and move.to_sq == self.en_passant_square:
            board[move.to_sq - 8 * side] = EMPTY

        if abs(piece) == KING and abs(move.to_sq - move.from_sq) == 2:
            rook_from, rook_to = castling_rook_squares(move.from_sq, move.to_sq)
            board[rook_to] = board[rook_from]
            board[rook_from] = EMPTY

        # castling rights: checking both squares covers king moves,
        # rook moves, and a rook being captured
        lost = CASTLING_SQUARES.get(move.from_sq, "") + CASTLING_SQUARES.get(
            move.to_sq, ""
        )
        rights = "".join(c for c in self.castling_rights if c not in lost)
        self.castling_rights = rights or "-"

        # new en passant square
        if is_pawn and abs(move.to_sq - move.from_sq) == 16:
            self.en_passant_square = (move.from_sq + move.to_sq) // 2
        else:
            self.en_passant_square = None

        if is_pawn or captured != EMPTY:
            self.halfmove_clock = 0
        else:
            self.halfmove_clock += 1

        if side == BLACK:
            self.fullmove_number += 1

        self.side_to_move = -side

    def unmake_move(self):
        undo = self.history.pop()
        move = undo.move
        board = self.board

        self.side_to_move = -self.side_to_move
        side = self.side_to_move 
        
        self.castling_rights = undo.castling_rights
        self.en_passant_square = undo.en_passant_square
        self.halfmove_clock = undo.halfmove_clock
        if side == BLACK:
            self.fullmove_number -= 1

        piece = PAWN * side if move.promotion else board[move.to_sq]
        board[move.from_sq] = piece
        board[move.to_sq] = undo.captured

        if abs(piece) == PAWN and move.to_sq == undo.en_passant_square:
            board[move.to_sq - 8 * side] = PAWN * -side

        if abs(piece) == KING and abs(move.to_sq - move.from_sq) == 2:
            rook_from, rook_to = castling_rook_squares(move.from_sq, move.to_sq)
            board[rook_from] = board[rook_to]
            board[rook_to] = EMPTY
