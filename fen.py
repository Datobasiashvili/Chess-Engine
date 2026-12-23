from constants import (
    EMPTY,
    SYMBOLS,
    LETTER_TO_PIECE,
    VALID_CASTLING_RIGHTS,
    WHITE,
    BLACK,
    FILES,
)
from position import Position
from board import square_index, square_name


def position_to_fen(position: Position) -> str:
    placement = _to_placement(position.get_board())
    side = "w" if position.get_side_to_move() == WHITE else "b"
    castling = position.castling_rights or "-"
    en_passant = (
        square_name(position.en_passant_square) if position.en_passant_square is not None else "-"
    )

    return (
        f"{placement} {side} {castling} {en_passant} "
        f"{position.halfmove_clock} {position.fullmove_number}"
    )


def parse_fen(fen: str) -> Position:
    fields = fen.split()
    if len(fields) != 6:
        raise ValueError("Invalid FEN given. FEN should include exactly 6 fields")

    board = _parse_placement(fields[0])
    side_to_move = _parse_side_to_move(fields[1])
    castling_rights = _parse_castling(fields[2])
    en_passant_square = _parse_en_passant(fields[3], side_to_move)
    halfmove_clock = _parse_clock(fields[4], "halfmove clock", 0)
    fullmove_number = _parse_clock(fields[5], "fullmove number", 1)

    return Position(
        board,
        side_to_move,
        castling_rights,
        en_passant_square,
        halfmove_clock,
        fullmove_number,
    )
    

# validators for FEN parsing
def _parse_placement(placement: str) -> list[int]:
    ranks = placement.split("/")
    if len(ranks) != 8:
        raise ValueError(f"Invalid piece placement: expected 8 ranks, got {len(ranks)}")

    board = [EMPTY] * 64

    # the first FEN rank is rank 8, which is rank index 7 in your board
    for rank, chunk in zip(range(7, -1, -1), ranks):
        if not chunk:
            raise ValueError("Invalid piece placement: empty rank")

        file = 0
        for ch in chunk:
            if ch.isascii() and ch.isdigit():
                empty_count = int(ch)
                if not 1 <= empty_count <= 8:
                    raise ValueError(f"Invalid empty square count in placement: {ch!r}")
                file += empty_count
            elif ch in LETTER_TO_PIECE:
                if file >= 8:
                    raise ValueError(
                        f"Invalid piece placement: rank too long: {chunk!r}"
                    )
                board[rank * 8 + file] = LETTER_TO_PIECE[ch]
                file += 1
            else:
                raise ValueError(f"Invalid piece symbol in placement: {ch!r}")

            if file > 8:
                raise ValueError(f"Invalid piece placement: rank too long: {chunk!r}")

        if file != 8:
            raise ValueError(f"Invalid piece placement: rank too short: {chunk!r}")

    return board


def _parse_side_to_move(field: str) -> int:
    if field == "w":
        return WHITE
    if field == "b":
        return BLACK
    raise ValueError(f"Invalid side to move: {field!r}")


def _parse_castling(field: str) -> str:
    if field not in VALID_CASTLING_RIGHTS:
        raise ValueError(f"Invalid castling rights: {field!r}")
    return field


def _parse_en_passant(field: str, side: int) -> int | None:
    if field == "-":
        return None
    expected_rank = "3" if side == BLACK else "6"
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


# helpers for position_to_fen() function
def _to_placement(board: list[int]) -> str:
    res = ""
    empty = 0

    for rank in range(7, -1, -1):
        for file in range(8):
            piece = board[rank * 8 + file]
            if piece != 0:
                if empty != 0:
                    res += str(empty)
                res += SYMBOLS[piece]
                empty = 0
            else:
                empty += 1

        if empty != 0:
            res += str(empty)
        empty = 0
        if rank != 0:
            res += "/"
    return res
