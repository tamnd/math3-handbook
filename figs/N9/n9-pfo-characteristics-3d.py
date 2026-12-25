"""N9, Chapter 2, fig:pfo-characteristics-3d. The solution surface woven from characteristics.

The graph of the solution of u_t + u u_x = 0 with g(x) = 1/(1 + x^2) for 0 <= t <= 1.2, as the surface
(xi + t g(xi), t, g(xi)). The program checks u = g(x - ut) on it, and that x increases with xi up to t = 1.2, so that
the surface is a graph. The strips between neighboring characteristics are drawn
from small to large xi: a ray from the eye goes back toward smaller xi, so each strip is behind the later ones.
"""

from mhb.figlib import FULL, figure


def g(x):
    return 1 / (1 + x * x)


ZS = 1.5
TMAX = 1.2


def xyz(xi, t):
    return (xi + t * g(xi), 2.2 * t, ZS * g(xi))


XI = [-3 + 0.1 * i for i in range(61)]
NT = 6
TS = [TMAX * k / NT for k in range(NT + 1)]
for t in TS:
    xs = [xyz(xi, t)[0] for xi in XI]
    assert all(q > p for p, q in zip(xs, xs[1:]))
    assert all(abs(g(xi) - g(x - t * g(xi))) < 1e-12 for xi, x in zip(XI, xs))

ALT = ("A surface in space over the (x, t) plane, seen from the side of small t. Its front edge is a thick bell-shaped "
       "curve, the graph of 1/(1 + x^2). Thin horizontal lines run on the surface from this curve to the back edge; "
       "the high ones shift further to the right, so the back profile leans to the right.")


@figure("n9-pfo-characteristics-3d", size=(FULL * 0.8, 2.3), view=(-68, 30), alt=ALT)
def surface(c):
    c.arrow3((-3.2, 0, 0), (4.6, 0, 0), color="muted", label="x", pos="right")
    c.arrow3((-3.2, 0, 0), (-3.2, 3.5, 0), color="muted", label="t", pos="above")
    c.arrow3((-3.2, 0, 0), (-3.2, 0, 1.9), color="muted", label="u", pos="above")
    c.path([xyz(x, TMAX) for x in XI], color="muted", width=0.7)
    for i in range(len(XI) - 1):
        a, b = XI[i], XI[i + 1]
        c.polygon([xyz(a, 0), xyz(b, 0), xyz(b, TMAX), xyz(a, TMAX)], fill="series1!14", color="series1!14", width=0.3)
        c.path([xyz(a, TMAX), xyz(b, TMAX)], color="muted", width=0.7)
        if i % 3 == 0:
            c.path([xyz(a, 0), xyz(a, TMAX)], color="series1", width=0.5)
    c.path([xyz(XI[-1], 0), xyz(XI[-1], TMAX)], color="series1", width=0.5)
    c.path([xyz(x, 0) for x in XI], color="ink", width=1.6)
