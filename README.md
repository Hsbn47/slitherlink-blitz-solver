# Slitherlink by two colours

[![make.fun · u-kin-slitherlink-blitz-fastest-exact-solver-wins-8e79ad86](https://make.fun/badge/u-kin-slitherlink-blitz-fastest-exact-solver-wins-8e79ad86.svg)](https://make.fun/bounty/u-kin-slitherlink-blitz-fastest-exact-solver-wins-8e79ad86?utm_source=github&utm_medium=readme&utm_campaign=u-kin-slitherlink-blitz-fastest-exact-solver-wins-8e79ad86)
[![rank](https://make.fun/badge/u-kin-slitherlink-blitz-fastest-exact-solver-wins-8e79ad86/Hsbn47/slitherlink-blitz-solver/rank.svg)](https://make.fun/bounty/u-kin-slitherlink-blitz-fastest-exact-solver-wins-8e79ad86/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kin-slitherlink-blitz-fastest-exact-solver-wins-8e79ad86)
[![reward](https://make.fun/badge/u-kin-slitherlink-blitz-fastest-exact-solver-wins-8e79ad86/Hsbn47/slitherlink-blitz-solver/reward.svg)](https://make.fun/bounty/u-kin-slitherlink-blitz-fastest-exact-solver-wins-8e79ad86?utm_source=github&utm_medium=readme&utm_campaign=u-kin-slitherlink-blitz-fastest-exact-solver-wins-8e79ad86)

`main.py` reads the one puzzle in `/input`, runs `solver.py` on it, and writes the loop to `/output`. Python 3.13, standard library only.

## Model

Every cell is inside or outside the loop. An edge is drawn where two neighbouring cells differ, so every vertex has an even degree by construction. Three things are left to enforce:

- each clue counts its neighbours of the other colour,
- no 2x2 checkerboard, which would be a vertex of degree four,
- the inside is connected and the outside is connected, which leaves one single loop.

## Board layout

A board is one Python integer. `W = C + 1`, and cell `(r, c)` is bit `(r + 1) * W + c`, so a border row and a border column that are always outside pad every row. Bit `p` says the cell is inside, and bit `p + N` says it is outside. Shifts by `1` and `W` reach the four neighbours, and each rule is written once and acts on all cells and both colours together.

## Search

1. Apply the clue rules until nothing changes, then the checkerboard rule.
2. Flood each colour through its own and the unknown cells. An unknown cell that cannot be reached takes the other colour, and a known one is a contradiction.
3. Guess a cell, inside first, and undo on contradiction. Cells whose guess failed are guessed first next time.

The flood stops early. If a region was connected before and some cells were lost, every path that broke passes a neighbour of a lost cell. Reaching all those neighbours again proves the whole region is still connected.

There is no randomness and no clock, so every run gives the same bytes.

## Loading

Every puzzle starts a new Python process, so the solver is compiled again each time, and on these boards that costs about as much CPU as solving. Compiling one 5 kB file makes the parser touch roughly 160 fresh pages of memory. `main.py` compiles `solver.py` one part at a time instead, so each part reuses the memory of the one before and only about 60 fresh pages are touched. In a sandbox that handles page faults itself, that is a large share of the run.
