# Tests

## Move generation vs the env

Random games against the kit's own env server (practice trial-0), comparing
this engine's legal moves with the env's `legal_moves` at every position:
180 positions over 8 games, 0 mismatches. Hand-built positions pass:
triple jump `g1e3c5a7`, crowning capture `b6d8`, crowning ends the move,
compulsory capture, king jumps in all four directions, a white man captures
forwards only.

## Speed

About 0.2–0.3 s a move at the 14,000-node budget on one local CPU.
A 24-game trial uses roughly 150–250 s of the 360 s clock, inside the
10 s per-move limit. Search depth is usually 7, 8 where it allows.

## Strength (practice trial-0, `grade-local --driver process`)

v1 (king 260, 9,000 nodes): Elo 908, 5W/14D/5L. v2 (+40-ply awareness):
Elo 882, 7W/12D/5L. v3 (king 130 + endgame scaling, 9,000 nodes): Elo 886,
3W/17D/4L. v4 (14,000 nodes): Elo 969, 6W/15D/3L. The kit starter scores Elo 168 on the same trial; one trial's Elo
varies by ~±30 with the house seed.
