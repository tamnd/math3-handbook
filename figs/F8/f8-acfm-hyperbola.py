"""F8, Chapter 5, fig:acfm-hyperbola. The shadow of xy = 1, and the image of (x, y) -> (x, xy).

The program checks on a grid of rational points that x is in the shadow of xy = 1 if and only if x != 0, and that
(u, v) is in the image of (x, y) -> (x, xy) if and only if u != 0 or (u, v) = (0, 0).
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure, tint

GRID = [Q(k, 2) for k in range(-6, 7)]
YS = {Q(n, d) for n in range(-12, 13) for d in range(1, 7)}
for x in GRID:
    assert (x != 0) == any(x * y == 1 for y in YS)
for u in GRID:
    for v in GRID:
        pre = [(u, v / u)] if u != 0 else [(Q(0), y) for y in GRID if 0 * y == v]
        assert all(a == u and a * b == v for a, b in pre)
        assert bool(pre) == (u != 0 or v == 0)
        if u == 0 and v == 0:
            assert pre                     # the origin comes back
        if u == 0 and v != 0:
            assert not pre                 # the rest of the line u = 0 is missing

ALT = ("Left: the two branches of the hyperbola xy = 1 and, on the x axis, its shadow: the whole axis drawn thick, "
       "with a hollow point at 0. Right: the u v plane shaded, the line u = 0 dashed and left out, and a filled "
       "point at the origin, which is in the image.")


@figure("f8-acfm-hyperbola", size=(FULL * 0.95, 2.3), panels=2, alt=ALT)
def hyperbola(p, q):
    p.axes(-2.6, 2.6, -2.6, 2.6, xticks=(), yticks=(), zero="")
    p.function(lambda x: 1 / x, 0.38, 2.6, color="accent")
    p.function(lambda x: 1 / x, -2.6, -0.38, color="accent")
    p.path([(-2.6, 0), (2.6, 0)], color="accent", width=2.2)
    p.point((0, 0), r=2.6, hollow=True, color="accent")
    p.label((1.3, 1 / 1.3), "xy = 1", pos="above right", size="footnotesize", color="accent")
    p.label((-2.3, 0), r"x \neq 0", pos="below", size="footnotesize", color="accent", gap=4)
    p.caption = "the shadow of the hyperbola"

    q.region([(-2.6, -2.6), (2.6, -2.6), (2.6, 2.6), (-2.6, 2.6)], color="accent", k=0.85)
    q.axes(-2.6, 2.6, -2.6, 2.6, xticks=(), yticks=(), xlabel="u", ylabel="v", zero="")
    q.path([(0, -2.6), (0, 2.6)], color="white", width=2.0)
    q.path([(0, -2.6), (0, 2.6)], color="muted", width=0.6, dash="dashed")
    q.point((0, 0), r=2.8, color="accent")
    q.label((1.3, 1.6), r"u \neq 0", pos="center", size="footnotesize", halo=True)
    q.caption = r"the image of $(x, y) \mapsto (x, xy)$"
