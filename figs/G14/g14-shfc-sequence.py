"""G14, Chapter 1, fig:shfc-sequence. The long exact sequence of a short exact sequence of sheaves, as a staircase.

The program checks the order of the groups: each connecting map goes from H^i of the third sheaf to H^(i+1) of the first.
"""

from mhb.figlib import FULL, figure

NAMES = (r"\mathcal{F}", r"\mathcal{G}", r"\mathcal{H}")
ORDER = [(i, s) for i in range(3) for s in range(3)]
STEPS = [(a, b) for a, b in zip(ORDER, ORDER[1:]) if a[0] != b[0]]
assert STEPS == [((0, 2), (1, 0)), ((1, 2), (2, 0))]

ALT = ("Three rows of groups. Row i has the i-th cohomology groups of F, G and H with arrows from left to right, and "
       "the first row starts with 0. From the end of the first and of the second row an arrow delta goes down to the "
       "start of the next row. The first of these arrows, from H^0 of H to H^1 of F, is thick and colored. The last "
       "row goes on to the right.")
DX, DY = 3.3, 1.25


def place(i, s):
    return (s * DX, -i * DY)


@figure("g14-shfc-sequence", size=(FULL, 1.75), alt=ALT)
def sequence(c):
    for i, s in ORDER:
        x, y = place(i, s)
        c.label((x, y), rf"H^{i}(X, {NAMES[s]})", pos="center")
        if s < 2:
            c.arrow((x + 0.95, y), (x + DX - 0.95, y), color="ink", width=0.8)
    c.label((-2.3, 0), "0", pos="center")
    c.arrow((-2.05, 0), (-0.95, 0), color="ink", width=0.8)
    for (i, s), (j, t) in STEPS:
        (x, y), (u, v) = place(i, s), place(j, t)
        first = i == 0
        c.arrow((x - 0.35, y - 0.33), (u + 0.55, v + 0.36), color="accent" if first else "ink", width=1.6 if first else 0.8)
        c.label(((x + u) / 2 + 1.5, (y + v) / 2 + 0.2), r"\delta", pos="above", color="accent" if first else "ink", gap=1.0)
    x, y = place(2, 2)
    c.arrow((x + 0.95, y), (x + 1.75, y), color="ink", width=0.8)
    c.label((x + 2.1, y), r"\cdots", pos="center")
