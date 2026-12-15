from move import Move
from board import square_name
from constants import (
    KNIGHT,
    KNIGHT_MOVES,
    KING,
    KING_MOVES,
    BISHOP,
    ROOK,
    QUEEN,
    PAWN
)


def generate_knight_moves(board: list[int], pos: int) -> list[Move]:
    if abs(board[pos]) != KNIGHT:
        raise ValueError(f"There is no knight on square: {square_name(pos)!r}")

    return generate_step_moves(board, pos, KNIGHT_MOVES)


def generate_king_moves(board: list[int], pos: int) -> list[Move]:
    if abs(board[pos]) != KING:
        raise ValueError(f"There is no king on square: {square_name(pos)!r}")

    return generate_step_moves(board, pos, KING_MOVES)


def generate_bishop_moves(board: list[int], pos: int) -> list[Move]:
    if abs(board[pos]) != BISHOP:
        raise ValueError(f"There is no bishop on square: {square_name(pos)!r}")

    return generate_diagonal_moves(board, pos)


def generate_rook_moves(board: list[int], pos: int) -> list[Move]:
    if abs(board[pos]) != ROOK:
        raise ValueError(f"There is no rook on square: {square_name(pos)!r}")

    return generate_sliding_moves(board, pos)


def generate_queen_moves(board: list[int], pos: int) -> list[Move]:
    if abs(board[pos]) != QUEEN:
        raise ValueError(f"There is no queen on square: {square_name(pos)!r}")

    return generate_sliding_moves(board, pos) + generate_diagonal_moves(board, pos)


def generate_pawn_moves(board: list[int], pos: int) -> list[Move]:
    pass


piece_to_func = {
    KNIGHT: generate_knight_moves,
    KING: generate_king_moves,
    BISHOP: generate_bishop_moves,
    ROOK: generate_rook_moves,
    QUEEN: generate_queen_moves,
    PAWN: generate_pawn_moves,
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


# helper functions
def generate_step_moves(board: list[int], pos: int, deltas: list[Move]):
    rank, file = divmod(pos, 8)
    moves = []
    for move in deltas:
        new_rank = rank + move[0]
        new_file = file + move[1]
        to_sq = new_rank * 8 + new_file
        if 0 <= new_rank <= 7 and 0 <= new_file <= 7 and board[pos] * board[to_sq] <= 0:
            moves.append(Move(pos, to_sq))

    return moves


def generate_diagonal_moves(board: list[int], pos: int) -> list[Move]:
    rank, file = divmod(pos, 8)
    moves = []
    directions = [(1, 1), (-1, 1), (-1, -1), (1, -1)]

    for dr, df in directions:
        for i in range(1, 8):
            new_rank = rank + dr * i
            new_file = file + df * i
            if not (0 <= new_rank <= 7 and 0 <= new_file <= 7):
                break

            to_sq = new_rank * 8 + new_file
            if board[pos] * board[to_sq] > 0:
                break

            if board[pos] * board[to_sq] < 0:
                moves.append(Move(pos, to_sq))
                break

            moves.append(Move(pos, to_sq))

    return moves


def generate_sliding_moves(board: list[int], pos: int) -> list[Move]:
    rank, file = divmod(pos, 8)
    moves = []
    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]

    for dr, df in directions:
        for i in range(1, 8):
            new_rank = rank + dr * i if dr != 0 else rank
            new_file = file + df * i if df != 0 else file

            if not (0 <= new_rank <= 7 and 0 <= new_file <= 7):
                break

            to_sq = new_rank * 8 + new_file
            if board[pos] * board[to_sq] > 0:
                break

            if board[pos] * board[to_sq] < 0:
                moves.append(Move(pos, to_sq))
                break

            moves.append(Move(pos, to_sq))

    return moves
