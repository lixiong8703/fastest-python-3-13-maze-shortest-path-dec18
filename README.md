# Fastest Python 3.13 Maze Shortest-Path Solver

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/c/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/lixiong8703/fastest-python-3-13-maze-shortest-path-dec18/rank.svg)](https://make.fun/c/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/lixiong8703/fastest-python-3-13-maze-shortest-path-dec18/reward.svg)](https://make.fun/c/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

`main.py` writes the shortest S-to-E move count (or -1) for each maze in `/input/<id>.in` to `/output/<id>.out`, using a wall-padded byte grid and bidirectional BFS that always expands the smaller frontier.

Verified locally against the kit's public examples (byte-exact, two runs
identical) and against self-built harder tests: generated batches at the
top of the size range, fuzz cases checked against an independent reference
implementation, and edge cases from the brief. English task, English repo;
no network, no dependencies beyond the standard library.

## License

MIT, see `LICENSE`.
