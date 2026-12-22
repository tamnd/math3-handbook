"""N9, Chapter 9, fig:phj-cone. The minimum over the base of the cone, for H = p^2/2, K = 1 and R = 2.

Here x = 0, t = 1 and g(y) = |y - 1|. The program checks that the best y is 1, that R = 2 works in part 1 of the theorem,
and that the point of the best path at the time s = 0.4 is the best one for the data u(., s).
"""

from mhb.figlib import FULL, figure

T, S, R = 1.0, 0.4, 2.0
YS = [k / 200 for k in range(-600, 601)]


def g(y):
    return abs(y - 1)


def value(x, t):
    """The minimum and its point, over the grid."""
    return min(((x - y) ** 2 / (2 * t) + g(y), y) for y in YS)


u, best = value(0, T)
assert best == 1 and abs(u - 0.5) < 1e-12
assert all(q * q / 2 - q > 0 for q in (2.001, 3, 10))
ZS = [k / 50 for k in range(-100, 101)]
two = min((z * z / (2 * (T - S)) + value(z, S)[0], z) for z in ZS)
assert abs(two[0] - u) < 1e-12 and abs(two[1] - (1 - S)) < 1e-12

ALT = ("A triangle with a horizontal base and its top at the point (x, t). Thin straight paths go from points of the base "
       "to the top. One path is thick. A dashed horizontal line at the height s crosses it in a marked point.")


@figure("n9-phj-cone", size=(FULL * 0.7, 2.1), aspect="auto", alt=ALT)
def draw(c):
    c.polygon([(-R, 0), (R, 0), (0, T)], fill="series1!14", color="series1!14", width=0.3)
    c.segment((-2.5, 0), (2.5, 0), color="ink", width=0.8)
    for y in (-2, -1.5, -1, -0.5, 0, 0.5, 1.5, 2):
        c.segment((y, 0), (0, T), color="muted", width=0.5)
    c.segment((-1.9, S), (1.9, S), color="ink", width=0.8, dash="dashed")
    c.segment((1, 0), (0, T), color="accent", width=1.8)
    c.point((1 - S, S), color="accent", r=1.8)
    c.point((1, 0), color="accent", r=1.8)
    c.point((0, T), color="ink", r=1.8)
    c.label((0, T), "(x, t)", pos="above", gap=3)
    c.label((1, 0), "y", pos="below", color="accent", gap=4)
    c.label((-R, 0), "x - Rt", pos="below", gap=4)
    c.label((R, 0), "x + Rt", pos="below", gap=4)
    c.label((1.9, S), "s", pos="right", gap=3)
