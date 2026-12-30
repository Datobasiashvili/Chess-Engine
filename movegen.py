from move import Move
from position import Position
from board import square_name
from attacks import is_square_attacked
from constants import (
    KNIGHT,
    KNIGHT_MOVES,
    KING,
    KING_MOVES,
    BISHOP,
    ROOK,
    QUEEN,
    PAWN,
    INITIAL_PAWN_RANKS,
    PROMOTION_RANKS,
    PROMOTION_PIECES,
    DIAGONAL_DIRECTIONS,
    SLIDING_DIRECTIONS,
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


def generate_pawn_moves(
    board: list[int], pos: int, side_to_move: int, en_passant_square: int | None = None
) -> list[Move]:
    if abs(board[pos]) != PAWN:
        raise ValueError(f"There is no pawn on square: {square_name(pos)!r}")

    pawn_moves = []
    rank, file = divmod(pos, 8)

    capture_rank = rank + side_to_move
    capture_files = (-1, 1)

    for capture_file in capture_files:
        new_file = file + capture_file
        if 0 <= capture_rank <= 7 and 0 <= new_file <= 7:
            capture_sq = capture_rank * 8 + new_file
            if capture_sq == en_passant_square:
                pawn_moves.append(Move(pos, capture_sq))
            if board[pos] * board[capture_sq] < 0:
                if capture_rank == PROMOTION_RANKS[side_to_move]:
                    for piece in PROMOTION_PIECES:
                        pawn_moves.append(Move(pos, capture_sq, piece))
                else:
                    pawn_moves.append(Move(pos, capture_sq))

    moves = [side_to_move, side_to_move * 2]
    # double moves
    if rank == INITIAL_PAWN_RANKS[side_to_move]:
        for move in moves:
            new_rank = rank + move
            to_sq = new_rank * 8 + file
            if board[to_sq] != 0:
                break
            if 0 <= new_rank <= 7 and 0 <= file <= 7:
                pawn_moves.append(Move(pos, to_sq))
    # single move
    else:
        new_rank = rank + side_to_move
        to_sq = new_rank * 8 + file
        if 0 <= new_rank <= 7 and board[to_sq] == 0:
            if new_rank == PROMOTION_RANKS[side_to_move]:
                for piece in PROMOTION_PIECES:
                    pawn_moves.append(Move(pos, to_sq, piece))
            else:
                pawn_moves.append(Move(pos, to_sq))

    return pawn_moves


piece_to_func = {
    KNIGHT: generate_knight_moves,
    KING: generate_king_moves,
    BISHOP: generate_bishop_moves,
    ROOK: generate_rook_moves,
    QUEEN: generate_queen_moves,
    PAWN: generate_pawn_moves,
}


def generate_pseudo_legal_moves(
    board: list[int], side_to_move: int, en_passant_square: int | None = None
) -> list[Move]:
    moves_for_side = []
    for sq, piece in enumerate(board):
        # emtpy square or enemy's piece
        if piece * side_to_move <= 0:
            continue
        generator = piece_to_func.get(abs(piece))
        if generator is None:
            continue
        if abs(piece) == PAWN:
            func = generator(board, sq, side_to_move, en_passant_square)
        else:
            func = generator(board, sq)
        moves_for_side.extend(func)
    return moves_for_side


# TODO: make generate_castling_moves(position) function and add them to legal_moves list, cause now generate_legal_moves does not generate any castling moves.
def generate_legal_moves(position: Position) -> list[Move]:
    side = position.side_to_move
    en_passant_sq = position.en_passant_square
    pseudo_moves = generate_pseudo_legal_moves(
        position.get_board(), side, en_passant_sq
    )
    
    legal_moves = []
    for move in pseudo_moves:
        position.make_move(move)
        king_sq = position.board.index(KING * side)
        
        if not is_square_attacked(position.board, king_sq, -side):
            legal_moves.append(move)
            
        position.unmake_move()
    return legal_moves


# helper functions
def generate_step_moves(board: list[int], pos: int, deltas: list[tuple[int, int]]):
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

    for dr, df in DIAGONAL_DIRECTIONS:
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

    for dr, df in SLIDING_DIRECTIONS:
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
