"""F8 Chapter 13, fig:omin-fibers. The curve x = y^3 - 3y as a family of finite sets over the x axis.

The number of real y with y^3 - 3y = x is found from the discriminant 27(4 - x^2) of the cubic. The program checks
the counts 1, 2, 3, 2, 1 at -3, -2, 0, 2, 3.
"""

from mhb.figlib import FULL, figure


def count(x):
    d = 27 * (4 - x * x)
    return 3 if d > 0 else 2 if d == 0 else 1


SAMPLES = (-3, -2, 0, 2, 3)
COUNT = [count(x) for x in SAMPLES]
assert COUNT == [1, 2, 3, 2, 1]
assert all((y - 1) ** 2 * (y + 2) == y ** 3 - 3 * y + 2 for y in range(-5, 6))
FIBERS = {-2: (-2, 1), 2: (-1, 2), 0: (-3 ** 0.5, 0, 3 ** 0.5)}
assert all(abs(y ** 3 - 3 * y - x) < 1e-12 for x, ys in FIBERS.items() for y in ys)

ALT = ("An S-shaped curve that has three branches over the x values from -2 to 2 and one branch outside. Dashed "
       "vertical lines at -2 and 2 pass through a turning point of the curve and one other point, and these four "
       "points are marked. Below the axis stand the numbers 1, 2, 3, 2, 1.")


@figure("f8-omin-fibers", size=(FULL * 0.75, 2.5), aspect="auto", alt=ALT)
def fibers(c):
    c.curve([(y ** 3 - 3 * y, y) for y in (k / 100 for k in range(-226, 227))], color="ink", width=1.2)
    base = -2.75
    c.arrow((-5.1, base), (5.3, base), width=0.5)
    c.label((5.3, base), "x", pos="right", size="footnotesize", gap=3)
    for x in (-2, 2):
        c.segment((x, base), (x, 2.5), color="muted", width=0.6, dash="dashed")
        c.tick((x, base))
        c.label((x, base), str(x), pos="below", size="footnotesize", gap=5)
        for y in FIBERS[x]:
            c.point((x, y), r=2.3, color="accent")
    for x, k in zip((-3.6, -2, 0, 2, 3.6), COUNT):
        c.label((x, -3.85), str(k), pos="center", size="small", color="accent")
