"""N5, Chapter 13, fig:ell-cubic.

The real points of two cubics y^2 = 4x^3 - g2 x - g3. Panel (a): g2 = 4, g3 = 0, so 4x^3 - 4x = 4(x - 1) x (x + 1) has
the three real roots e1 = 1, e2 = 0, e3 = -1, and the real points form a closed oval over [e3, e2] and an unbounded
branch over [e1, infinity). Panel (b): g2 = -4, g3 = 0, so 4x^3 + 4x has the single real root 0 and the real points form
one unbounded branch.

The method: the program checks the roots, computes the discriminants g2^3 - 27 g3^2 (64 and -64, both nonzero) and draws
y = +-sqrt(4x^3 - g2 x - g3) where the cubic is not negative, with the two halves joined at the roots.
"""

import math

from mhb.figlib import FULL, figure


def cubic(g2, g3):
    return lambda x: 4 * x ** 3 - g2 * x - g3


PA, PB = cubic(4, 0), cubic(-4, 0)
assert all(abs(PA(e)) < 1e-12 for e in (1, 0, -1))
assert 4 ** 3 - 27 * 0 == 64 and (-4) ** 3 - 27 * 0 == -64
assert all(PB(x) < 0 for x in (-2, -1, -0.1)) and all(PB(x) > 0 for x in (0.1, 1, 2))


def branch(p, x0, x1, n=400):
    """The closed or open curve y^2 = p(x) over [x0, x1], where p >= 0, sampled densely near the roots."""
    xs = [x0 + (x1 - x0) * (1 - math.cos(math.pi * k / n)) / 2 for k in range(n + 1)]
    top = [(x, math.sqrt(max(p(x), 0))) for x in xs]
    return [(x, -y) for x, y in reversed(top)] + top[1:]


ALT = ("Two panels with axes. On the left, a closed oval crossing the x-axis at -1 and 0, and to its right a curve "
       "that opens to the right, crossing the x-axis at 1 and rising steeply up and down. On the right, a single curve "
       "that crosses the x-axis at 0 and opens to the right.")


@figure("n5-ell-cubic", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def cubic_fig(a, b):
    a.view(-1.6, 2.0, -3.1, 3.1)
    a.axes(-1.3, 1.6, -2.8, 2.8, xlabel="x", ylabel="y", xticks=[], yticks=[-2, 2], over=0.2, zero="")
    a.curve(branch(PA, -1, 0))
    a.curve(branch(PA, 1, 1.52))
    for e, lab in ((1, "e_1"), (0, "e_2"), (-1, "e_3")):
        a.point((e, 0), lab, pos="below right" if e > 0 else "below left")
    a.caption = r"$y^2 = 4x^3 - 4x$"
    b.view(-1.6, 2.0, -3.1, 3.1)
    b.axes(-1.3, 1.6, -2.8, 2.8, xlabel="x", ylabel="y", xticks=[-1, 1], yticks=[-2, 2], over=0.2)
    b.curve(branch(PB, 0, 0.98))
    b.caption = r"$y^2 = 4x^3 + 4x$"
