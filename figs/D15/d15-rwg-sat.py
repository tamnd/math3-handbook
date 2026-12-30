"""D15, Chapter 5, fig:rwg-sat. The agreement X of the 2-SAT walk with a fixed solution, for n = 5.

The program checks the bound h(k) = n^2 - k^2 of prop:rwg-two-sat: the values 25, 24, 21, 16, 9, 0; the step
h(0) - h(1) = 1 from 0, where the walk goes up surely; and, for 0 < k < n, the drift inequality
(h(k + 1) + h(k - 1)) / 2 <= h(k) - 1 of the worst walk, which goes up and down with probability 1/2 each.
"""

from fractions import Fraction

from mhb.figlib import figure, style

n = 5
h = [n * n - k * k for k in range(n + 1)]
assert h == [25, 24, 21, 16, 9, 0]
assert h[1] <= h[0] - 1
for k in range(1, n):
    assert Fraction(h[k + 1] + h[k - 1], 2) <= h[k] - 1

ALT = ("Six circles in a row, the states 0 to 5; the state 5 has a double circle. Curved arrows above the row go "
       "from each state to the next one: the arrow from 0 to 1 is marked 1, and the arrows from 1, 2, 3 and 4 are "
       "marked at least 1/2. Curved arrows below the row go from 1, 2, 3 and 4 to the state before, each marked at "
       "most 1/2. Under the row, in color, are the bounds 25, 24, 21, 16, 9 and 0, one under each state, with the "
       "name n squared minus k squared at the left.")

D = 0.95
RAD = 0.17


def bend(p, q, lift, k=24):
    """Points of a quadratic Bezier arc from p to q whose middle is lifted by `lift`."""
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + 2 * lift
    return [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * mx + t * t * q[0],
             (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * my + t * t * q[1]) for t in (i / k for i in range(k + 1))]


@figure("d15-rwg-sat", size=(0.85 * 5.3, 1.85), aspect="equal", alt=ALT)
def draw(c):
    xs = [D * k for k in range(n + 1)]
    for k, x in enumerate(xs):
        c.circle((x, 0.0), RAD, width=style.VECTOR)
        if k == n:
            c.circle((x, 0.0), RAD - 0.045, width=style.VECTOR)
        c.label((x, 0.0), str(k), pos="center", size="footnotesize")
        c.label((x, -0.74), str(h[k]), pos="center", color="series2", size="footnotesize")
    c.label((-0.75, -0.74), "n^2 - k^2", pos="center", color="series2", size="footnotesize")
    for k in range(n):
        p, q = (xs[k] + 0.1, 0.14), (xs[k + 1] - 0.1, 0.14)
        c.path(bend(p, q, 0.11), width=style.VECTOR, arrow="->")
        c.label(((p[0] + q[0]) / 2, 0.27), "1" if k == 0 else r"\ge \tfrac{1}{2}", pos="above",
                size="scriptsize", gap=1.0)
    for k in range(1, n):
        p, q = (xs[k] - 0.1, -0.14), (xs[k - 1] + 0.1, -0.14)
        c.path(bend(p, q, -0.11), width=style.VECTOR, arrow="->")
        c.label(((p[0] + q[0]) / 2, -0.27), r"\le \tfrac{1}{2}", pos="below", size="scriptsize", gap=1.0)
