"""N9, Chapter 10, fig:pcs-jump. A curve x = s(t) in the (x, t) plane, the two limits, and the normal (1, -s')."""

from mhb.figlib import FULL, figure


def curve(t):
    return 0.9 + 0.55 * t + 0.13 * t * t


def slope(t):
    return 0.55 + 0.26 * t


T0 = 1.5
assert abs((curve(T0 + 1e-6) - curve(T0 - 1e-6)) / 2e-6 - slope(T0)) < 1e-8
P = (curve(T0), T0)
N = (1.0, -slope(T0))
assert abs(N[0] * slope(T0) + N[1] * 1.0) < 1e-12   # normal to the tangent (s', 1)

ALT = ("The plane with x across and t upward. A curve goes up and to the right. On its left is the letter u with a minus "
       "sign, on its right u with a plus sign. An arrow from a point of the curve points to the right and down, at a right "
       "angle to the curve. A shaded disc is drawn around the point.")


@figure("n9-pcs-jump", size=(FULL * 0.6, 2.2), aspect="equal", alt=ALT)
def draw(c):
    c.axes(0, 4.4, 0, 2.9, xlabel="x", ylabel="t", xticks=[], yticks=[], over=0.15)
    c.circle(P, 0.95, fill="series2!14", color="muted", width=0.5)
    c.path([(curve(0.05 * k), 0.05 * k) for k in range(0, 57)], color="series1", width=1.5)
    c.arrow(P, (P[0] + 0.72 * N[0], P[1] + 0.72 * N[1]), color="ink", width=1.0)
    c.label((P[0] + 0.72 * N[0], P[1] + 0.72 * N[1]), "(1, -\\sigma'(t))", pos="right", size="footnotesize", gap=3, halo=True)
    c.point(P, r=1.8)
    c.label((P[0] - 0.55, P[1] + 0.1), "u_-", pos="center")
    c.label((P[0] + 0.62, P[1] + 0.1), "u_+", pos="center")
    c.label((curve(2.75), 2.75), "x = \\sigma(t)", pos="right", size="footnotesize", color="series1", gap=4)
