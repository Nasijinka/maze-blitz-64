"""64-Maze Blitz solver.

Reads the only file in /input, writes answers to /output/<id>.out.

Approach: bidirectional breadth-first search, always expanding the
smaller frontier one whole layer at a time, over a flat bytearray.
Each maze keeps its input row stride (C + 1, the newline acting as a
right-hand wall) with one wall row padded above and below, then a
bytes translation table maps cells to small codes: 0 open, 1 wall,
2 visited-from-S, 3 visited-from-E.  Neighbours are index +/- 1 and
+/- stride, so the inner loop is plain integer arithmetic and
bytearray lookups, with no coordinate pairs, sets or dictionaries.
Expanding the smaller frontier makes walled-off pockets exhaust
quickly and roughly halves the searched area on open grids; the
first meeting edge between the two visited regions gives the exact
shortest distance (both regions are complete BFS balls, and any
shorter path would already have produced a meeting edge).
"""

import os

# '.' -> 0 open, '#'/'\n' -> 1 wall, 'S'/'E' -> 0 (marked separately).
_TABLE = bytes(
    0 if c in b".SE" else 1 for c in range(256)
)


def solve(data):
    """Return the list of answers for the batch in `data` (bytes)."""
    nl = data.index(b"\n")
    t = int(data[:nl])
    pos = nl + 1
    answers = []
    append = answers.append
    table = _TABLE
    for _ in range(t):
        nl = data.index(b"\n", pos)
        r_str, c_str = data[pos:nl].split()
        rows = int(r_str)
        cols = int(c_str)
        pos = nl + 1
        stride = cols + 1
        size = rows * stride
        raw = data[pos:pos + size]
        pos += size
        start = raw.index(83) + stride  # 'S', shifted by the pad row
        goal = raw.index(69) + stride   # 'E'
        wall_row = b"#" * stride
        grid = bytearray((wall_row + raw + wall_row).translate(table))
        grid[start] = 2
        grid[goal] = 3
        front_a = [start]
        front_b = [goal]
        dist_a = 0
        dist_b = 0
        answer = -1
        while front_a and front_b:
            if len(front_a) <= len(front_b):
                front, other, mark = front_a, 3, 2
                dist_a += 1
                dist = dist_a + dist_b
            else:
                front, other, mark = front_b, 2, 3
                dist_b += 1
                dist = dist_a + dist_b
            nxt = []
            nxt_append = nxt.append
            found = False
            # Neighbours unrolled: building a 4-tuple per cell costs
            # measurably more than the extra source lines.
            for cell in front:
                nb = cell - 1
                v = grid[nb]
                if v == 0:
                    grid[nb] = mark
                    nxt_append(nb)
                elif v == other:
                    found = True
                    break
                nb = cell + 1
                v = grid[nb]
                if v == 0:
                    grid[nb] = mark
                    nxt_append(nb)
                elif v == other:
                    found = True
                    break
                nb = cell - stride
                v = grid[nb]
                if v == 0:
                    grid[nb] = mark
                    nxt_append(nb)
                elif v == other:
                    found = True
                    break
                nb = cell + stride
                v = grid[nb]
                if v == 0:
                    grid[nb] = mark
                    nxt_append(nb)
                elif v == other:
                    found = True
                    break
            if found:
                answer = dist
                break
            if mark == 2:
                front_a = nxt
            else:
                front_b = nxt
        append(answer)
    return answers


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    out = "\n".join(map(str, solve(data))) + "\n"
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write(out)


if __name__ == "__main__":
    main()
