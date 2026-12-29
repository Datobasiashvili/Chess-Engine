from move import Move
from constants import EMPTY, BLACK, PAWN, KING
from typing import NamedTuple

class Undo(NamedTuple):
    move: Move
    captured: int
    castling_rights: str
    en_passant_square: int | None
    halfmove_clock: int

# TODO: 
# finish castling rook, when king moves 2 files, rook should move too.
# and adjust the castling rights for make_move
# add unmake_move which should:
# 1. pop the last Undo from history.
# 2. flip side_to_move back
# 3. take the piece from to_sq and get back it to from_sq, adjust the promotion as well.
# 4. if it was caslting, move the rook back.
# 5. restore castling rights
# 6. if it was en-passant, move it back.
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
        piece = board[move.from_sq]
        prev_castling = self.castling_rights
        prev_en_passant_square = self.en_passant_square
        prev_halfmove = self.halfmove_clock
        capture = board[move.to_sq]
        
        en_passant = (abs(piece) == PAWN and move.to_sq == prev_en_passant_square)
        
        if self.side_to_move == BLACK:
            self.fullmove_number += 1

        if move.promotion:
            board[move.to_sq] = move.promotion * self.side_to_move
        else:
            board[move.to_sq] = board[move.from_sq]

        
        if en_passant:
            board[move.to_sq - 8 * self.side_to_move] = EMPTY
            
        # move that created en-passant for the opponent:
        if abs(piece) == PAWN and abs(move.to_sq - move.from_sq) == 16:
            self.en_passant_square = (move.from_sq + move.to_sq) // 2
        else:
            self.en_passant_square = None
            
        if abs(piece) == PAWN:
            self.halfmove_clock = 0
            
        if board[move.to_sq] != 0 and board[move.from_sq] != 0:
            self.halfmove_clock = 0 
            
        # castling moves:
        if piece == KING and abs(move.to_sq - move.from_sq) == 2:
            pass
            
        
        board[move.from_sq] = EMPTY
        
        self.history.append(
            Undo(move, capture, prev_castling, prev_en_passant_square,  prev_halfmove)
        )
        
        self.side_to_move = -self.side_to_move
                
        
