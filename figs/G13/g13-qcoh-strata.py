"""G13, Chapter 8, fig:qcoh-strata. The rank of the cokernel of a circulant matrix at the points of the plane over F_5."""

from mhb.figlib import WIDE, figure, tint

P = 5


def rank(rows):
    rows, r = [[a % P for a in row] for row in rows], 0
    for j in range(len(rows[0])):
        i = next((i for i in range(r, len(rows)) if rows[i][j]), None)
        if i is None:
            continue
        rows[r], rows[i] = rows[i], rows[r]
        inv = pow(rows[r][j], P - 2, P)
        for i in range(r + 1, len(rows)):
            f = rows[i][j] * inv
            rows[i] = [(a - f * b) % P for a, b in zip(rows[i], rows[r])]
        r += 1
    return r


RANKS = {(x, y): 3 - rank([[x, y, 1], [y, 1, x], [1, x, y]]) for x in range(P) for y in range(P)}
ONE = sorted(p for p, r in RANKS.items() if r == 1)
assert ONE == [(0, 4), (1, 3), (2, 2), (3, 1), (4, 0)] and all((x + y + 1) % P == 0 for x, y in ONE)
assert [p for p, r in RANKS.items() if r == 2] == [(1, 1)]

ALT = ("A square grid of 5 by 5 numbers with the coordinates from 0 to 4. The five numbers on the falling diagonal are 1, joined by a "
       "line. The number at (1, 1) is 2, in a darker circle. All other 19 numbers are 0.")


@figure("g13-qcoh-strata", size=(WIDE, 2.45), alt=ALT)
def strata(c):
    sx, sy = 1.35, 0.85
    for k in range(P):
        c.segment((0, k * sy), ((P - 1) * sx, k * sy), color="light", width=0.5, layer=0)
        c.segment((k * sx, 0), (k * sx, (P - 1) * sy), color="light", width=0.5, layer=0)
        c.label((k * sx, -0.75 * sy), str(k), pos="center", size="footnotesize", color="muted")
        c.label((-0.7 * sx, k * sy), str(k), pos="center", size="footnotesize", color="muted")
    c.segment((-0.3 * sx, 4.3 * sy), (4.3 * sx, -0.3 * sy), color="accent", width=1.0, layer=0)
    for (x, y), r in RANKS.items():
        c.circle((x * sx, y * sy), 0.22 if r == 0 else 0.3, color="accent" if r else None, width=1.0,
                 fill=["white", tint("accent", 0.8), tint("accent", 0.45)][r], layer=1)
        c.label((x * sx, y * sy), str(r), pos="center", size="footnotesize")
    c.label((4.35 * sx, -0.3 * sy), "x + y + 1 = 0", pos="right", gap=4, size="footnotesize")
    c.label((4.75 * sx, -0.95 * sy), "x", pos="center", size="footnotesize")
    c.label((-0.7 * sx, 4.75 * sy), "y", pos="center", size="footnotesize")
