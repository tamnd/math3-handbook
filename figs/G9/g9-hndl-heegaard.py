"""G9, Chapter 7, fig:hndl-heegaard. The curves B and S of the lens space L(5, 2) on the torus.

The torus is the unit square with opposite sides identified. B is the line x = 1/2, and S is the closed curve y = 2x/5 + 1/10, which runs
five times around in the direction of x and twice in the direction of y. The program checks that S closes up after x has grown
by 5, that S and B meet in five points, and that S has the same direction at all of them.
"""

from fractions import Fraction as F

from mhb.figlib import WIDE, figure
from mhb.figlib.tikz import tint

P, Q = 5, 2
START = F(1, 10)


def pieces():
    """The segments of S in the square."""
    out, x, y = [], F(0), START
    while x < P:
        nx = min(F(int(x) + 1), x + (int(y) + 1 - y) * F(P, Q))
        ny = y + (nx - x) * F(Q, P)
        out.append(((x - int(x), y - int(y)), (nx - int(x), ny - int(y))))
        x, y = nx, ny
    assert x == P and y == Q + START
    return out


PIECES = pieces()
HITS = sorted(a[1] + (F(1, 2) - a[0]) * F(Q, P) for a, b in PIECES if a[0] < F(1, 2) < b[0])
assert len(HITS) == P and len(set(HITS)) == P and all(b[0] > a[0] for a, b in PIECES)
assert all(v - u == F(1, P) for u, v in zip(HITS, HITS[1:]))

ALT = ("A square whose opposite sides are marked with equal arrows. A vertical line B goes through the middle. Parallel lines with a "
       "small slope form one closed curve S, which meets B in five points at equal distances.")


@figure("g9-hndl-heegaard", size=(WIDE * 0.9, 2.3), alt=ALT)
def heegaard(ax):
    ax.view(-0.28, 1.28, -0.12, 1.12)
    ax.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], fill=tint("muted", 0.92), color="muted", width=0.8)
    for y in (0, 1):
        ax.path([(0.09, y), (0.15, y)], color="muted", width=0.9, arrow="->")
    for x in (0, 1):
        for y in (0.19, 0.225):
            ax.path([(x, y - 0.05), (x, y)], color="muted", width=0.9, arrow="->")
    for a, b in PIECES:
        ax.segment([float(c) for c in a], [float(c) for c in b], color="series2", width=1.3)
    ax.segment((0.5, 0), (0.5, 1), color="series1", width=1.5)
    for y in HITS:
        ax.point((0.5, float(y)), color="ink", r=2.1)
    ax.label((0.5, 1), "B", pos="above", color="series1", gap=3)
    ax.label((1, 0.5), "S", pos="right", color="series2", gap=4)
