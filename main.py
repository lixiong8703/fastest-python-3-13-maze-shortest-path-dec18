"""Maze shortest-path solver: bidirectional BFS on a wall-padded byte grid.

Reads mazes from /input/<id>.in (MAKEFUN_INPUT_DIR overrides, stdin as a
local fallback), separated by one empty line, and writes one answer per
maze to /output/<id>.out: the number of moves in a shortest S-to-E path,
or -1 when E is unreachable.

Each maze is copied into a bytearray with a one-cell wall border, so the
four neighbours of any cell are plain index offsets with no edge checks
and no row wrap. Two BFS frontiers grow from S and E, always expanding
the smaller one a level at a time; the first meeting that the level bound
proves optimal gives the answer. Open grids and long corridors therefore
cost roughly half the cells a one-way search would touch.
"""
import os
import sys
from array import array

WALL = 35  # '#'


def solve_maze(rows):
    """rows: list of bytes, one maze. Return shortest moves or -1."""
    r_count = len(rows)
    c_count = len(rows[0])
    width = c_count + 2
    grid = bytearray(b"#" * (width * (r_count + 2)))
    start = goal = -1
    for r, row in enumerate(rows):
        base = (r + 1) * width + 1
        grid[base:base + c_count] = row
        s = row.find(83)  # 'S'
        if s >= 0:
            start = base + s
        e = row.find(69)  # 'E'
        if e >= 0:
            goal = base + e
    size = len(grid)
    dist_a = array("i", [-1]) * size
    dist_b = array("i", [-1]) * size
    dist_a[start] = 0
    dist_b[goal] = 0
    front_a = [start]
    front_b = [goal]
    depth_a = 0
    depth_b = 0
    best = -1
    while front_a and front_b:
        if best >= 0 and depth_a + depth_b >= best:
            break
        # Expand the smaller frontier by one level.
        if len(front_a) <= len(front_b):
            front, dist, other = front_a, dist_a, dist_b
            depth_a += 1
            depth = depth_a
            from_a = True
        else:
            front, dist, other = front_b, dist_b, dist_a
            depth_b += 1
            depth = depth_b
            from_a = False
        nxt = []
        append = nxt.append
        grid_local = grid
        for cell in front:
            for nb in (cell - 1, cell + 1, cell - width, cell + width):
                if grid_local[nb] != WALL and dist[nb] < 0:
                    dist[nb] = depth
                    od = other[nb]
                    if od >= 0:
                        total = depth + od
                        if best < 0 or total < best:
                            best = total
                    else:
                        append(nb)
        if from_a:
            front_a = nxt
        else:
            front_b = nxt
    return best


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    try:
        for entry in sorted(os.listdir(in_dir)):
            if entry.endswith(".in"):
                name = entry
                break
    except OSError:
        name = None
    if name is not None:
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
    else:
        data = sys.stdin.buffer.read()
        name = "stdin.in"
    answers = []
    for block in data.strip(b"\n").split(b"\n\n"):
        if not block:
            continue
        rows = block.split(b"\n")
        answers.append(str(solve_maze(rows)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(answers))
        if answers:
            fh.write("\n")


if __name__ == "__main__":
    main()
