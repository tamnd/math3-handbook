"""A15, Chapter 3, fig:schz-complements. The four complements of V_4 in A_4 in a table of the three cosets of V_4."""

from itertools import permutations

from mhb.figlib import FULL, figure, tint


def mul(p, q):
    return tuple(p[i] for i in q)


def inv(p):
    return tuple(p.index(i) for i in range(4))


def name(p):
    out, seen = "", set()
    for i in range(4):
        c = [i]
        while p[c[-1]] != i:
            c.append(p[c[-1]])
        if len(c) > 1 and i not in seen:
            out += "(" + r"\ ".join(str(k + 1) for k in c) + ")"
        seen |= set(c)
    return out or "1"


A4 = [p for p in permutations(range(4)) if sum(p[i] > p[j] for j in range(4) for i in range(j)) % 2 == 0]
V4 = [p for p in A4 if mul(p, p) == (0, 1, 2, 3)]
FIX = {p: [i for i in range(4) if p[i] == i] for p in A4}
G = next(p for p in A4 if name(p) == r"(1\ 2\ 3)")
ROWS = [3, 2, 1, 0]             # the fixed points of the rows from top to bottom


def column(coset):
    return [next(p for p in coset if FIX[p] == [i]) for i in ROWS]


COLS = [sorted(V4), column([mul(v, G) for v in V4]), column([mul(v, mul(G, G)) for v in V4])]
assert sorted(sum(COLS, [])) == sorted(A4) and len(V4) == 4
T = next(p for p in V4 if name(p) == r"(1\ 2)(3\ 4)")
MOVE = {k: COLS[1].index(mul(mul(T, p), inv(T))) for k, p in enumerate(COLS[1])}
assert MOVE == {0: 1, 1: 0, 2: 3, 3: 2}     # the fixed points 4, 3, 2, 1: it exchanges H_4 with H_3 and H_2 with H_1
ALT = ("A table with four rows and three columns. The first column has the identity and the three products of two transpositions of V4. The "
       "second has the 3-cycles 1 2 3, 1 4 2, 1 3 4 and 2 4 3, the third their inverses. Each row of these two columns has its own symbol, a "
       "circle, a square, a triangle or a diamond, for the complements H4, H3, H2 and H1. The identity has a thick frame. In the middle "
       "column a double arrow joins the first two rows, and another one the last two rows.")


def symbol(c, k, x, y, s=0.14):
    if k == 0:
        c.circle((x, y), s, color="accent", width=1.1, fill=tint("accent", 0.5))
    else:
        pts = {1: [(-s, -s), (s, -s), (s, s), (-s, s)], 2: [(-1.2 * s, -s), (1.2 * s, -s), (0, 1.2 * s)],
               3: [(0, -1.35 * s), (1.35 * s, 0), (0, 1.35 * s), (-1.35 * s, 0)]}[k]
        c.path([(x + a, y + b) for a, b in pts], color="accent", width=1.1, closed=True, fill=tint("accent", 0.5))


@figure("a15-schz-complements", size=(FULL, 2.5), alt=ALT)
def complements(c):
    w, h = 3.1, 0.85
    for i in range(4):
        c.segment((i * w, 0), (i * w, 4 * h), color="muted", width=0.5)
    for j in range(5):
        c.segment((0, j * h), (3 * w, j * h), color="muted", width=0.5)
    for i, col in enumerate(COLS):
        for k, p in enumerate(col):
            x, y = (i + 0.5) * w, (3.5 - k) * h
            c.label((x, y), name(p), pos="center", size="small")
            if i:
                symbol(c, k, i * w + 0.4, y)
            if p == (0, 1, 2, 3):
                c.rounded_rect(x - 0.4, y - 0.28, x + 0.4, y + 0.28, 0.08, color="accent", width=1.9)
    for k, m in MOVE.items():
        if k < m:
            x = 1.86 * w
            c.arrow((x, (3.5 - k) * h - 0.05), (x, (3.5 - m) * h + 0.05), both=True, width=1.0)
    for i, text in enumerate(["V_4", r"V_4\,(1\ 2\ 3)", r"V_4\,(1\ 3\ 2)"]):
        c.label(((i + 0.5) * w, 4 * h + 0.3), text, pos="center", size="small")
    for k, i in enumerate(ROWS):
        c.label((3 * w + 0.4, (3.5 - k) * h), f"H_{i + 1}", pos="center", size="small")
