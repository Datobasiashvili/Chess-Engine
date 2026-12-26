from constants import PIECE_VALUES, PIECE_WEIGHTS, MG_TABLE, EG_TABLE

def evaluate(board: list[int]) -> int:
    score = 0
    mg_score = 0
    eg_score = 0
    phase = 0
    for i, piece in enumerate(board):
        if piece == 0:
            continue
        
        phase += PIECE_WEIGHTS.get(abs(piece), 0)
        score += PIECE_VALUES[piece]
        
        mg_pst = MG_TABLE[abs(piece)]
        eg_pst = EG_TABLE[abs(piece)]

        # i ^ 56 is same as (7 - rank) * 8 + file
        # i ^ 56 flips the board.
        if piece > 0:
            mg_score += mg_pst[i ^ 56]
            eg_score += eg_pst[i ^ 56]
        else:
            mg_score -= mg_pst[i]
            eg_score -= eg_pst[i]

    phase = min(phase, 24)
    tapered = int((mg_score * phase + eg_score * (24 - phase)) / 24)
    return score + tapered
