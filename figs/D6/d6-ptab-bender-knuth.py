"""D6, Chapter 1, fig:ptab-bender-knuth. The involution for i = 2 on a skew tableau of shape (7, 4, 2)/(2).

The program finds the entries 2 and 3 that share a column, calls the others free, and exchanges the numbers of free 2
and free 3 in each row. It checks that both fillings are skew tableaux, that the map is its own inverse, and that the
weight (1, 6, 4) becomes (1, 4, 6).
"""

from mhb.figlib import FULL, figure, style, tint

I = 2
START = [2, 0, 0]
ROWS = [[2, 2, 2, 2, 3], [1, 2, 3, 3], [2, 3]]
T = {(r, START[r] + j): v for r, row in enumerate(ROWS) for j, v in enumerate(row)}


def tied(t):
    """The columns with both an I and an I + 1, as pairs of cells."""
    return [((r, j), (r + 1, j)) for (r, j), v in t.items() if v == I and t.get((r + 1, j)) == I + 1]


def free(t):
    no = {q for pair in tied(t) for q in pair}
    return sorted(q for q, v in t.items() if v in (I, I + 1) and q not in no)


def involution(t):
    out = dict(t)
    for r in {r for r, _ in t}:
        row = [q for q in free(t) if q[0] == r]
        b = sum(t[q] == I + 1 for q in row)
        for k, q in enumerate(row):
            out[q] = I if k < b else I + 1
    return out


def ok(t):
    return all(t.get((r, j + 1), 99) >= v and t.get((r + 1, j), 99) > v for (r, j), v in t.items())


def weight(t):
    return tuple(list(t.values()).count(v) for v in (1, 2, 3))


N = involution(T)
assert ok(T) and ok(N) and involution(N) == T and free(T) == free(N)
assert weight(T) == (1, 6, 4) and weight(N) == (1, 4, 6)
assert [N[0, j] for j in range(2, 7)] == [2, 2, 2, 3, 3] and [N[2, j] for j in range(2)] == [3, 3]

B = 0.32
SHIFT = 7 * B + 0.72

ALT = ("Two skew tableaux with an arrow from the first to the second and back. The first has the rows 2 2 2 2 3, moved "
       "two places to the right, then 1 2 3 3 and 2 3. The second has 2 2 2 3 3, then 1 2 3 3 and 3 3. In both, "
       "three columns hold a 2 above a 3, and a gray line joins the two. The last three cells of row 1 and the first "
       "cell of row 3 are colored.")


@figure("d6-ptab-bender-knuth", size=(FULL, 1.55), alt=ALT)
def bk(c):
    for t, x0 in ((T, 0.0), (N, SHIFT)):
        fr = set(free(t))
        for (r, j), v in t.items():
            x, y = x0 + j * B, -r * B
            c.polygon([(x, y), (x + B, y), (x + B, y - B), (x, y - B)], width=0.6,
                      fill=tint("accent", 0.6) if (r, j) in fr else None)
            c.label((x + B / 2, y - B / 2), str(v), pos="center", size="small")
        for (r, j), (s, _) in tied(t):
            x = x0 + (j + 0.5) * B
            c.segment((x, -(r + 0.5) * B - 0.09), (x, -(s + 0.5) * B + 0.09), color="muted", width=2.0)
        c.label((x0 + 3.5 * B, -3 * B - 0.1), "(" + ", ".join(map(str, weight(t))) + ")", pos="below", size="small")
    c.arrow((7 * B + 0.14, -0.9 * B), (SHIFT - 0.14, -0.9 * B), both=True, width=style.VECTOR)
