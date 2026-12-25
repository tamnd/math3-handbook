"""N5, Chapter 12, fig:gz-gamma-real.

The gamma function on the real line from -4.6 to 4.6, cut at |y| = 5, with its poles at 0, -1, -2, -3 and -4. Between
two poles the graph has one turning point: (-0.504, -3.545), (-1.573, 2.302), (-2.611, -0.888) and (-3.635, 0.245).
On the positive axis the minimum is (1.462, 0.886).

The method: the program evaluates math.gamma, locates each turning point by a ternary search on log |Gamma|, which
is convex between two poles, and checks the values quoted and the sign (-1)^n of Gamma on (-n - 1, -n).
"""

import math

from mhb.figlib import FULL, figure


def turn(a, b):
    f = lambda x: math.log(abs(math.gamma(x)))
    for _ in range(200):
        m1, m2 = a + (b - a) / 3, b - (b - a) / 3
        if f(m1) < f(m2):
            b = m2
        else:
            a = m1
    return (a + b) / 2


TURNS = [turn(-n - 1 + 1e-9, -n - 1e-9) for n in range(4)] + [turn(0.5, 3)]
assert [(round(x, 3), round(math.gamma(x), 3)) for x in TURNS] == [
    (-0.504, -3.545), (-1.573, 2.302), (-2.611, -0.888), (-3.635, 0.245), (1.462, 0.886)]
for n in range(5):
    assert all((-1) ** (n + 1) * math.gamma(-n - k / 10) > 0 for k in range(1, 10))

ALT = ("The graph of the gamma function between -4.6 and 4.6. On the right it falls from large values near 0 to a "
       "minimum near 1.46 and rises again through 1, 1 and 2 at x = 1, 2 and 3. On the left there are vertical "
       "dashed lines at 0, -1, -2, -3 and -4, and between them branches that alternate in sign and shrink in height.")


def piece(a, b, ym=5.0):
    pts = []
    for k in range(401):
        x = a + (b - a) * k / 400
        y = math.gamma(x)
        if abs(y) <= ym:
            pts.append((x, y))
    return pts


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-gz-gamma-real", size=(FULL * 0.62, 1.8), aspect="auto", alt=ALT)
def gamma_real(c):
    # No y tick at -4: the branch on (-1, 0) runs through its label.
    halo_axes(c, -4.6, 4.6, -5, 5, xlabel="x", ylabel="", xticks=[-4, -3, -2, -1, 1, 2, 3, 4], yticks=[-2, 2, 4])
    for n in range(5):
        c.segment((-n, -5), (-n, 5), color="muted", dash="dashed")
    for a, b in [(1e-3, 4.6)] + [(-n - 1 + 1e-3, -n - 1e-3) for n in range(4)] + [(-4.6, -4 - 1e-3)]:
        c.curve(piece(a, b), color="accent")
    c.label((3.55, math.gamma(3.55)), r"\Gamma(x)", pos="left", size="footnotesize")
