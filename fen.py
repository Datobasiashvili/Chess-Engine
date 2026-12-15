from constants import EMPTY, LETTER_TO_PIECE, VALID_CASTLING_RIGHTS, WHITE, BLACK, FILES
from position import Position
from board import square_index

def parse_placement(placement: str) -> list[int]:
    ranks = placement.split('/')
    if len(ranks) != 8:
        raise ValueError(f"Invalid piece placement: expected 8 ranks, got {len(ranks)}")
    
    board = [EMPTY] * 64
    sq = 0
    
    for chunk in reversed(ranks):
        if not chunk:
            raise ValueError("Invalid piece placement: empty rank")
        
        for ch in chunk:
            if (ch.isascii() and ch.isdigit()):
                empty_count = int(ch)
                if not 1 <= empty_count <= 8:
                    raise ValueError(f"Invalid empty square count in placement: {ch!r}")
                sq += empty_count
            elif ch in LETTER_TO_PIECE:
                board[sq] = LETTER_TO_PIECE[ch]
                sq += 1
            else: 
                raise ValueError(f"Invalid piece symbol in placement: {ch!r}")
            
    return board
            

def parse_fen(fen: str) -> Position:
    fields = fen.split()
    if len(fields) != 6:
        raise ValueError("Invalid FEN given. FEN should include exactly 6 fields")
    
    board = parse_placement(fields[0])
    side_to_move = _parse_side_to_move(fields[1])
    castling_rights = _parse_castling(fields[2])
    en_passant = _parse_en_passant(fields[3], side_to_move)
    halfmove_clock = _parse_clock(fields[4], "halfmove clock", 0)
    fullmove_number = _parse_clock(fields[5], "fullmove number", 1)
    
    return Position(board, side_to_move, castling_rights, en_passant, halfmove_clock, fullmove_number)


# validators for FEN parsing
def _parse_side_to_move(field: str) -> int:
    if field == 'w':
        return WHITE
    if field == 'b':
        return BLACK
    raise ValueError(f"Invalid side to move: {field!r}")

def _parse_castling(field: str) -> str:
    if not field in VALID_CASTLING_RIGHTS:
        raise ValueError(f"Invalid castling rights: {field!r}")
    return field


def _parse_en_passant(field: str, side: int) -> int | None:
    if field == '-':
        return None
    expected_rank = '3' if side == BLACK else '6'
    if len(field) != 2 or field[0] not in FILES or field[1] != expected_rank:
        raise ValueError(f"Invalid en passant square: {field!r}")
    return square_index(field)
    
    
def _parse_clock(field: str, name: str, minimum: int) -> int:
    if not (field.isascii() and field.isdigit()):
        raise ValueError(f"Invalid {name}: {field!r}")
    value = int(field)
    if value < minimum:
        raise ValueError(f"Invalid {name}: {field!r}")
    return value