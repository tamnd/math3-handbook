"""A3, Chapter 7, fig:sdp-crt-diagonal. The powers of (1, 1) in Z/2 x Z/3 and in Z/2 x Z/4.

Each cell (a, b) is a square, with a in Z/2 across and b up. The walk k -> k(1, 1) moves one step to the right and one
step up, and wraps at the edges. In Z/2 x Z/3 the walk visits all six cells before it returns, so (1, 1) has order 6 and
the group is cyclic. In Z/2 x Z/4 it returns after lcm(2, 4) = 4 steps and visits only half of the cells. The program
computes the walks and writes the step k in each visited cell.
"""

from math import lcm

from mhb.figlib import FULL, figure

ALT = ("Left: a table with two columns and three rows; the numbers 0 to 5 fill all six cells along a diagonal that "
       "wraps around. Right: a table with two columns and four rows; the numbers 0 to 3 fill four cells and the other "
       "four cells stay empty and shaded.")

CASES = [(2, 3), (2, 4)]


def walk(m, n):
    seen, x, k = {}, (0, 0), 0
    while x not in seen:
        seen[x] = k
        x, k = ((x[0] + 1) % m, (x[1] + 1) % n), k + 1
    assert k == lcm(m, n)
    return seen


@figure("a3-sdp-crt-diagonal", size=(FULL, 2.4), panels=2, alt=ALT)
def crt(*panels):
    caps = [r"$\mathbb{Z}/2 \times \mathbb{Z}/3$: six steps, every cell",
            r"$\mathbb{Z}/2 \times \mathbb{Z}/4$: four steps, half of the cells"]
    for c, (m, n), cap in zip(panels, CASES, caps):
        w = walk(m, n)
        s = 0.7
        for a in range(m):
            for b in range(n):
                pts = [(s * a, s * b), (s * a + s, s * b), (s * a + s, s * b + s), (s * a, s * b + s)]
                if (a, b) in w:
                    c.polygon(pts, color="muted", width=0.5)
                    c.label((s * a + s / 2, s * b + s / 2), str(w[(a, b)]), pos="center", size="footnotesize")
                else:
                    c.region(pts, color="muted", k=0.85, edge="muted", width=0.5)
        order = sorted(w, key=w.get)
        for x, y in zip(order, order[1:]):
            if y[0] > x[0] and y[1] > x[1]:
                c.path([(s * x[0] + s * 0.68, s * x[1] + s * 0.68), (s * y[0] + s * 0.32, s * y[1] + s * 0.32)],
                       color="series1", width=0.7, arrow="->")
        for a in range(m):
            c.label((s * a + s / 2, -0.22), str(a), pos="center", size="scriptsize", color="muted")
        for b in range(n):
            c.label((-0.22, s * b + s / 2), str(b), pos="center", size="scriptsize", color="muted")
        c.caption = cap
