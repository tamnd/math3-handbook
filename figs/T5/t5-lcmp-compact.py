"""T5, Chapter 2, fig:lcmp-compact. The classes modulo pi and pi^2 for q = 3, and the classes for an infinite residue field.

The program checks that the inner discs of the picture are disjoint and lie in the outer ones.
"""

from math import cos, hypot, pi, sin

from mhb.figlib import FULL, figure, tint


def thirds(center, r, k):
    d = 0.52 * r
    return [(center[0] + d * cos(pi / 2 + 2 * pi * j / 3), center[1] + d * sin(pi / 2 + 2 * pi * j / 3), k * r)
            for j in range(3)]


BIG = (0.0, 0.0, 1.0)
ONE = thirds((0, 0), 1.0, 0.41)
TWO = [t for x, y, r in ONE for t in thirds((x, y), r, 0.40)]
assert len(ONE) == 3 and len(TWO) == 9
for discs in (ONE, TWO):
    for i, a in enumerate(discs):
        assert all(hypot(a[0] - b[0], a[1] - b[1]) > a[2] + b[2] + 1e-6 for b in discs[:i])
assert all(hypot(x, y) + r < 1 for x, y, r in ONE)
COLS, R = 6, 0.125
GRID = [(2.55 + 0.29 * i, 0.44 - 0.29 * j) for j in range(3) for i in range(COLS)]

ALT = ("Left, a large disc for the ring of integers with three discs in it, each with three smaller discs. Right, a "
       "box for the ring of integers with rows of equal disjoint discs that go on without an end.")


@figure("t5-lcmp-compact", size=(FULL, 2.3), aspect="equal", alt=ALT)
def plot(c):
    c.view(-1.75, 4.65, -1.45, 1.08)
    c.circle((0, 0), 1.0, color="ink", width=0.9)
    for x, y, r in ONE:
        c.circle((x, y), r, color="accent", width=0.9, fill=tint("accent", 0.9))
    for x, y, r in TWO:
        c.circle((x, y), r, color="accent", width=0.6, fill=tint("accent", 0.6))
    c.label((-0.88, 0.86), r"\mathcal{O}_K", pos="center", size="footnotesize", gap=0)
    c.rounded_rect(2.3, -0.75, 4.5, 0.75, 0.12, color="ink", width=0.9)
    for x, y in GRID:
        c.circle((x, y), R, color="accent", width=0.9, fill=tint("accent", 0.9))
    for j in range(3):
        c.label((2.55 + 0.29 * COLS - 0.02, 0.44 - 0.29 * j), r"\cdots", pos="center", size="footnotesize", gap=0)
    c.label((3.28, -0.53), r"\vdots", pos="center", size="footnotesize", gap=0)
    c.label((2.3, 0.92), r"\mathcal{O}_K", pos="center", size="footnotesize", gap=0)
    c.text((0, -1.3), r"(a) $q = 3$", size="footnotesize", gap=0)
    c.text((3.4, -1.3), r"(b) $k$ infinite", size="footnotesize", gap=0)
