# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Nasijinka/maze-blitz-64/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Nasijinka/maze-blitz-64/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

For each maze in the batch, the fewest 4-direction steps from `S` to `E`, or `-1` when unreachable.

## Approach

Bidirectional breadth-first search that always expands the smaller frontier one whole layer at a time, over a flat `bytearray`. Each maze keeps its input row stride (`C + 1`, so the newline acts as a right-hand wall) with one wall row padded above and below, and a bytes translation table maps cells to small codes (open / wall / visited-from-S / visited-from-E). Neighbours are index ±1 and ±stride, unrolled, so the inner loop is plain integer arithmetic and bytearray lookups — no coordinate pairs, sets or dictionaries. Expanding the smaller frontier makes walled-off pockets exhaust quickly and roughly halves the searched area on open grids; the first meeting edge between the two complete BFS regions gives the exact shortest distance.

Verified against all three public examples (including the 40-maze, ~212,000-cell practice test).

## Run

```sh
python3 main.py
```

Reads the only file in `/input/<id>.in` and writes answers to `/output/<id>.out`, one per maze.
