# Chess Engine

A chess engine written from scratch in Python, built to learn how engines work under the hood.

> **Status:** work in progress. It can read positions, generate moves and detect attacked squares, but it can't play a game yet.

## Features

- [x] Board representation and terminal printing
- [x] FEN parsing and export
- [x] Pseudo-legal move generation, including double pawn pushes, en passant and promotion
- [x] Square attack detection
- [ ] Evaluation (material done, piece-square tables in progress)
- [ ] Castling move generation
- [ ] `make_move` / `unmake_move`
- [ ] Legal move filtering
- [ ] Search

## Design

### Board

The board is a flat list of 64 integers, indexed as `rank * 8 + file`, with both counted from 0 (so `a1 = 0` and `h8 = 63`).

- Positive values are white pieces
- Negative values are black pieces
- `0` is an empty square

### Position

The `Position` class holds the full game state:

| Attribute | Meaning |
|---|---|
| `board` | The 64-square list |
| `side_to_move` | `1` for white, `-1` for black |
| `castling_rights` | A string such as `"KQkq"`, or `"-"` |
| `en_passant_square` | A square index, or `None` |
| `halfmove_clock` | Half-moves since the last capture or pawn move |
| `fullmove_number` | Current move number |

### Moves

A `Move` stores `from_sq`, `to_sq` and `promotion` (an unsigned piece constant, `0` if there is no promotion).

## Project structure

| File | Purpose |
|---|---|
| `main.py` | Entry point |
| `constants.py` | Piece constants, symbols and piece values |
| `board.py` | Board printing and square helpers |
| `position.py` | `Position` class |
| `fen.py` | FEN parsing and export |
| `move.py` | `Move` class |
| `movegen.py` | Move generation |
| `evaluate.py` | Position evaluation |

## Getting started

You need Python 3.

```bash
python3 main.py
```

## Roadmap

1. Finish evaluation, castling and `make_move` / `unmake_move`
2. Add legal move generation and search
3. Profile, and possibly rewrite the slow parts in C++
4. Build a web interface with the MERN stack