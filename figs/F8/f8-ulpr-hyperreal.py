"""F8, Chapter 3, fig:ulpr-hyperreal. The line of the nonstandard real numbers with a microscope at a real point r.

The program computes with polynomials in an infinitely small number e, written as lists of coefficients and ordered by
the first coefficient that is not 0. It checks that r - e, r, r + e, r + 2e have the standard part r, that the lens
x -> (x - r) / e sends them to points at distance 1, and that r + e^2 is sent infinitely near to the image of r.
"""

import math

from mhb.figlib import FULL, figure, tint

R = 3


def less(x, y):
    d = [b - a for a, b in zip(x, y)]
    return next((v > 0 for v in d if v), False)


POINTS = {"r - \\varepsilon": (R, -1, 0), "r": (R, 0, 0), "r + \\varepsilon": (R, 1, 0),
          "r + 2\\varepsilon": (R, 2, 0)}
values = list(POINTS.values())
assert all(less(x, y) for x, y in zip(values, values[1:]))
assert all(less((0, 1, 0), (1 / n, 0, 0)) for n in range(1, 1000))      # e is below each 1/n
assert {x[0] for x in values} == {R}                                    # the standard parts
LENS = {name: (x[1], x[2]) for name, x in POINTS.items()}               # (x - r) / e
assert [v[0] for v in LENS.values()] == [-1, 0, 1, 2] and all(v[1] == 0 for v in LENS.values())
assert (0, 1) != LENS["r"] and (R, 0, 1)[1] == LENS["r"][0]             # r + e^2 goes to e, infinitely near 0

ALT = ("Below: a horizontal line with the name *R and the marked points r - 1, r and r + 1. A small circle lies around "
       "the point r, and two thin lines lead from it up to a large circle, the lens. In the lens a piece of the line "
       "is shown with four points at equal distances, r minus epsilon, r, r plus epsilon and r plus 2 epsilon. A "
       "label says that the magnification is 1 over epsilon.")


@figure("f8-ulpr-hyperreal", size=(FULL * 0.95, 2.5), alt=ALT)
def hyperreal(c):
    big, small, y, x0 = 1.85, 0.16, 2.55, 0.35
    c.circle((0, 0), small, color="accent", width=0.8)
    c.circle((x0, y), big, color="accent", width=1.0, fill=tint("accent", 0.93))
    d, dr = math.hypot(x0, y), big - small                              # the two common tangents of the circles
    base, off = math.atan2(y, x0), math.acos(-dr / d)
    for s in (1, -1):
        u = (math.cos(base + s * off), math.sin(base + s * off))
        assert abs((x0 * u[0] + y * u[1]) + dr) < 1e-9
        c.segment((-small * u[0], -small * u[1]), (x0 - big * u[0], y - big * u[1]), color="accent", width=0.6)
    c.path([(-5.6, 0), (5.6, 0)], color="ink", width=0.8, arrow="<->")
    c.label((5.6, 0), r"{}^*\mathbb{R}", pos="right", size="small", gap=4)
    for k, name in ((-1, "r - 1"), (0, "r"), (1, "r + 1")):
        c.tick((3.4 * k, 0), (0, 1), length=5)
        c.label((3.4 * k, -0.12), name, pos="below", size="footnotesize", gap=5)
    half = big * 0.985
    c.segment((x0 - half, y), (x0 + half, y), color="ink", width=0.8)
    for name, (t, _) in LENS.items():
        p = (0.85 * t, y)
        c.point(p, r=2.4, color="accent" if name == "r" else "ink")
        c.label(p, name, pos="above" if t in (0, 2) else "below", size="footnotesize", gap=6)
    c.label((x0 + big + 0.35, y + 0.9), r"\text{magnification } 1 / \varepsilon", pos="right", size="footnotesize",
            gap=0)
