"""N11, Chapter 2, fig:esm-exponents. The Sobolev exponent p* = np/(n - p) for n = 2, 3, 4.

The program checks the starting points (1, n/(n - 1)), the marked values for p = 2, and 1/p* = 1/p - 1/n.
"""

from mhb.figlib import WIDE, figure


def star(n, p):
    return n * p / (n - p)


TOP = 10.0
for n in (2, 3, 4):
    assert abs(star(n, 1) - n / (n - 1)) < 1e-12
    for p in (1.1, 1.5, 1.9):
        assert abs(1 / star(n, p) - (1 / p - 1 / n)) < 1e-12
assert star(3, 2) == 6 and star(4, 2) == 4

ALT = ("Three rising curves over the interval from p = 1 to p = 4. Each starts a little above the dashed line q = p and "
       "bends up, faster and faster, toward the vertical line p = n. Points at p = 2 are marked at the heights 6 for n = 3 "
       "and 4 for n = 4.")


@figure("n11-esm-exponents", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 4.2, 0, TOP, xlabel="p", ylabel="p^*", xticks=[1, 2, 3, 4], yticks=[2, 4, 6, 8, 10], over=0.12)
    c.segment((0, 0), (4.2, 4.2), color="muted", width=0.6, dash="dashed")
    c.label((3.7, 3.7), "q = p", pos="below right", size="scriptsize", gap=2)
    for n, col in ((2, "muted"), (3, "accent"), (4, "ink")):
        end = TOP * n / (TOP + n)
        c.segment((n, 0), (n, TOP), color="muted", width=0.4, dash="dotted")
        c.path([(p, star(n, p)) for p in (1 + (end - 1) * i / 200 for i in range(201))], color=col, width=1.3)
        c.point((1, star(n, 1)), color=col, r=1.5)
    c.label((1.42, star(2, 1.42)), "n = 2", pos="above left", size="scriptsize", gap=2)
    c.label((2.15, star(3, 2.15)), "n = 3", pos="above left", size="scriptsize", color="accent", gap=2)
    c.label((2.72, star(4, 2.72)), "n = 4", pos="below right", size="scriptsize", gap=2)
    c.point((2, 6), color="accent", r=2)
    c.point((2, 4), color="ink", r=2)
