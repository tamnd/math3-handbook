"""C1, Chapter 2, fig:nle-system. Newton's method for the circle x^2 + y^2 = 4 and the parabola y = x^2 - 1.

The program runs Newton's method for systems from (1, 1) as the Go function NewtonSystem of examples/C1/roots does,
with the Jacobian matrix [[2x, 2y], [2x, -1]], and checks the numbers of the text: the first point (5/3, 4/3), the
max norm errors 1.5e-1, 6.8e-3, 1.5e-5, 7.4e-11 and 0, and the intersection (1.5174899135519797,
1.3027756377319946) from x^2 = (1 + sqrt 13)/2.
"""

import math

from mhb.figlib import FULL, figure, style

PX, PY = math.sqrt((1 + math.sqrt(13)) / 2), (math.sqrt(13) - 1) / 2


def step(x, y):
    f1, f2 = x * x + y * y - 4, x * x - 1 - y
    a, b, c, d = 2 * x, 2 * y, 2 * x, -1.0
    if abs(c) > abs(a):            # partial pivoting, as Solve does
        a, b, c, d, f1, f2 = c, d, a, b, f2, f1
    l = c / a
    s2 = (-f2 + l * f1) / (d - l * b)
    s1 = (-f1 - b * s2) / a
    return x + s1, y + s2


XS = [(1.0, 1.0)]
for _ in range(5):
    XS.append(step(*XS[-1]))
E = [max(abs(x - PX), abs(y - PY)) for x, y in XS]
assert XS[1] == (1.6666666666666667, 1.3333333333333333)
assert [f"{e:.1e}" for e in E[1:6]] == ["1.5e-01", "6.8e-03", "1.5e-05", "7.4e-11", "0.0e+00"]
assert XS[5] == (1.5174899135519797, 1.3027756377319946) == (PX, PY)

ALT = ("Two panels. Left: the circle of radius 2 about the origin and the parabola y = x^2 - 1, which cross at two "
       "points, about (1.517, 1.303) and (-1.517, 1.303), with a small box around the right one. Right: the box "
       "enlarged, from x = 0.9 to 1.8. Arrows go from the start (1, 1) to (1.667, 1.333), then to (1.524, 1.303), "
       "then onto the crossing.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("c1-nle-system", size=(FULL, 2.4), panels=2, share=False, ratios=(1, 1.1), aspect="equal", alt=ALT)
def system(left, right):
    halo_axes(left, -2.3, 2.3, -2.2, 2.3, xlabel="x", ylabel="y", xticks=[-2, -1, 1, 2], yticks=[-2, -1, 1, 2],
              over=0.2)
    left.circle((0, 0), 2, color="accent", width=style.CURVE)
    left.function(lambda x: x * x - 1, -1.8, 1.8, color="accent", width=style.CURVE)
    left.polygon([(0.9, 0.95), (1.8, 0.95), (1.8, 1.45), (0.9, 1.45)], color="muted", width=style.CONSTR)
    for p in ((PX, PY), (-PX, PY)):
        left.point(p, r=1.5, hollow=True)
    right.polygon([(0.9, 0.95), (1.8, 0.95), (1.8, 1.45), (0.9, 1.45)], color="muted", width=style.CONSTR)
    right.function(lambda x: x * x - 1, 1.397, 1.565, color="accent", width=style.CURVE)
    right.function(lambda x: math.sqrt(4 - x * x), 1.37, 1.75, color="accent", width=style.CURVE)
    for p, q in zip(XS[:3], XS[1:4]):
        right.arrow(p, q, color="ink", width=style.VECTOR)
    right.point(XS[0], r=1.4)
    right.label(XS[0], "(1, 1)", pos="above left", halo=True)  # on the frame of the zoom
    right.point((PX, PY), r=1.6, hollow=True)
    right.label((1.66, 1.0), r"x^2 + y^2 = 4", pos="above left", size="footnotesize")
    right.label((1.45, 1.1025), r"y = x^2 - 1", pos="left", size="footnotesize")
