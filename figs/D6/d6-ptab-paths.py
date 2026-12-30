"""D6, Chapter 1, fig:ptab-paths. The bijection of Hillman and Grassl on the filling 0 1 2 | 1 2 of shape (3, 2).

The program runs the removal steps and records the cells. It checks that each filling is a reverse plane partition,
that each path has as many cells as the hook of the recorded cell, and that the table of counts is 0 1 1 | 1 0.
"""

from mhb.figlib import FULL, figure, style, tint

LAM = (3, 2)
CONJ = [sum(r > j for r in LAM) for j in range(LAM[0])]
START = {(0, 0): 0, (0, 1): 1, (0, 2): 2, (1, 0): 1, (1, 1): 2}


def hook(i, j):
    return LAM[i] - j + CONJ[j] - i - 1


def step(t):
    s = min(j for (_, j), v in t.items() if v)
    path = [(CONJ[s] - 1, s)]
    while True:
        i, j = path[-1]
        if t.get((i - 1, j)) == t[i, j]:
            path.append((i - 1, j))
        elif (i, j + 1) in t:
            path.append((i, j + 1))
        else:
            break
    return path, (path[-1][0], s), {q: v - (q in path) for q, v in t.items()}


STEPS, COUNT, t = [], dict.fromkeys(START, 0), START
while any(t.values()):
    assert all(t.get((i, j + 1), 99) >= v >= 0 and t.get((i + 1, j), 99) >= v for (i, j), v in t.items())
    path, cell, new = step(t)
    assert len(path) == hook(*cell)
    STEPS.append((t, path, cell))
    COUNT[cell] += 1
    t = new
assert [p for _, p, _ in STEPS] == [[(1, 0), (1, 1)], [(1, 1), (0, 1), (0, 2)], [(0, 2)]]
assert [q for _, _, q in STEPS] == [(1, 0), (0, 1), (0, 2)]
assert [COUNT[q] for q in sorted(COUNT)] == [0, 1, 1, 1, 0]
assert sum(hook(*q) * n for q, n in COUNT.items()) == sum(START.values()) == 6

B, GAP = 0.36, 0.3

ALT = ("Three fillings of the shape with rows of 3 and 2 cells, and a table of counts. The first has the rows 0 1 2 and "
       "1 2; the path is row 2, and the ring is on its first cell. The second has 0 1 2 and 0 1; the path goes from the "
       "last cell of row 2 up and then right, and the ring is on the middle cell of row 1. The third has 0 0 1 and "
       "0 0; the path is the last cell of row 1, and the ring is on it. The table of counts has the rows 0 1 1 and "
       "1 0.")


@figure("d6-ptab-paths", size=(FULL, 1.25), alt=ALT)
def paths(c):
    def mid(q, x0):
        return x0 + (q[1] + 0.5) * B, -(q[0] + 0.5) * B

    for k in range(4):
        x0 = k * (3 * B + GAP)
        t, path, cell = STEPS[k] if k < 3 else (COUNT, [], None)
        for (i, j), v in t.items():
            x, y = x0 + j * B, -i * B
            c.polygon([(x, y), (x + B, y), (x + B, y - B), (x, y - B)], width=0.6,
                      fill=tint("accent", 0.65) if (i, j) in path else None)
            c.label(mid((i, j), x0), str(v), pos="center", size="small")
        for p, q in zip(path, path[1:]):
            (a, b), (u, v) = mid(p, x0), mid(q, x0)
            d = 0.13 / B
            c.arrow((a + d * (u - a), b + d * (v - b)), (u - d * (u - a), v - d * (v - b)), color="accent",
                    width=style.VECTOR)
        if cell:
            c.circle(mid(cell, x0), 0.115, color="ink", width=1.0)
            i, j = cell
            c.label((x0 + 1.5 * B, -2 * B - 0.08), rf"h({i + 1}, {j + 1}) = {hook(i, j)}", pos="below", size="small")
        else:
            c.label((x0 + 1.5 * B, -2 * B - 0.08), r"m_\pi", pos="below", size="small")
