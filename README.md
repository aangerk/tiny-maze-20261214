# Tiny Maze Shortest Path: Fewest Python Bytes Wins

[![make.fun · u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![rank](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/aangerk/tiny-maze-20261214/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![reward](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/aangerk/tiny-maze-20261214/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)

`main.py` (337 bytes) reads the only file in `/input`, writes the same
`<id>.out` in `/output`, one shortest-path length per maze (`-1` if
unreachable).

## How it works

Tokens are whitespace-split; each maze's rows are joined with `#` into one
string of stride `C+1`, plus a trailing row of `#`. The separators block
left/right wrap between rows, and the trailing pad also absorbs up-steps
from the top row (negative indices land in the pad) and down-steps from
the bottom row, so neighbours are just `i±1, i±(C+1)` with a single
`!= '#'` test. Breadth-first search expands a frontier set one step at a
time, subtracting the visited set (which starts aliased to the frontier
set), so the layer count when `E` first appears is the exact fewest
4-direction steps; an empty frontier means unreachable, printed as `-1`
via `d*(e in f)or-1` (valid since `S != E`, so a found distance is ≥ 1).

## Tests

All 3 kit examples (`ex1-brief`, `ex2-edges`, `p1-practice`) match the
reference outputs exactly, twice each (deterministic), the practice test
in ~0.1–0.4 s locally against its 4 s cap. A further 68 mazes — 1×2, 2×1,
unreachable, wrap-around traps, 1×100, 100×1, open 100×100, and 60 random
mazes — match an independent deque BFS reference.

## License

MIT — see LICENSE.
