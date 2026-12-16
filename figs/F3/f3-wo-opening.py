"""F3, Chapter 3, fig:wo-opening. Four well-orders drawn as rows of ticks: omega, omega + 1, omega times 2 and omega squared.

Each row lies in an interval of length L. The n-th element of a copy of omega sits at the fraction 1 - R**n of its
interval, so the points crowd toward the right end and every point has a next one. The program checks that each row
is increasing in the order of the well-order that it draws.
"""

from mhb.figlib import FULL, figure

L, R, N = 10.0, 0.72, 14


def omega(a, b, n=N):
    """The first n points of a copy of omega in the interval [a, b)."""
    return [a + (b - a) * (1 - R ** k) for k in range(n)]


ROWS = [
    (r"\omega", omega(0, L)),
    (r"\omega + 1", omega(0, L) + [L]),
    (r"\omega \cdot 2", omega(0, L / 2) + omega(L / 2, L)),
    (r"\omega^2", [x for j in range(9) for x in omega(L * (1 - 0.6 ** j), L * (1 - 0.6 ** (j + 1)), 10 - j)]),
]
for _, xs in ROWS:
    assert all(a < b for a, b in zip(xs, xs[1:]))   # the drawing keeps the order
    assert xs[-1] <= L

ALT = ("Four horizontal rows of dots. The first row, omega, has dots that crowd toward the right end without reaching "
       "it. The second row, omega plus 1, is the same with one more dot at the right end. The third row, omega times "
       "2, has two such crowding copies, one after the other. The fourth row, omega squared, has a sequence of "
       "crowding copies, each shorter than the one before, which themselves crowd toward the right end.")


@figure("f3-wo-opening", size=(FULL, 1.9), alt=ALT)
def opening(c):
    for i, (name, xs) in enumerate(ROWS):
        y = -1.1 * i
        c.segment((0, y), (L, y), color="light")
        c.label((-0.3, y), name, pos="left")
        for x in xs:
            c.point((x, y), r=1.3 if x < L - 0.3 or x == L else 0.8, color="accent" if x == L else "ink")
