"""N1, Chapter 6, fig:int-uniform. One delta for all points, against a delta that shrinks to 0.

(a) f(x) = x^2 on [0, 1] with epsilon = 0.25. Since |x^2 - a^2| <= 2 |x - a| there, the same delta = 0.125 works at
every point: each box of width 2 delta and height 2 epsilon, centred on the graph, holds the graph over its base. The
boxes sit at a = 0.2, 0.55 and 0.9. (b) f(x) = 1/x on (0, 1] with epsilon = 0.5. The largest delta that works at a is
epsilon a^2 / (1 + epsilon a), which is 0.254, 0.1 and 0.039 at a = 0.85, 0.5 and 0.3, and tends to 0 as a tends to 0. The program
checks on a grid that each graph stays in its box, and that a delta 10 percent larger fails in (b).
"""

from mhb.figlib import FULL, figure, style

E1, D1 = 0.25, 0.125
E2 = 0.5


def d2(a):
    return E2 * a * a / (1 + E2 * a)


def fits(f, a, d, e):
    return all(abs(f(a - d + 2 * d * i / 400) - f(a)) <= e + 1e-12 for i in range(1, 400))


for a in (0.2, 0.55, 0.9):
    assert fits(lambda x: x * x, a, D1, E1)
for a in (0.85, 0.5, 0.3):
    assert fits(lambda x: 1 / x, a, d2(a), E2) and not fits(lambda x: 1 / x, a, 1.1 * d2(a), E2)
assert abs(d2(0.85) - 0.2535) < 1e-3 and abs(d2(0.5) - 0.1) < 1e-9 and abs(d2(0.3) - 0.0391) < 1e-3


def box(c, a, fa, d, e):
    c.region([(a - d, fa - e), (a + d, fa - e), (a + d, fa + e), (a - d, fa + e)], color="accent", k=0.85)
    c.polygon([(a - d, fa - e), (a + d, fa - e), (a + d, fa + e), (a - d, fa + e)], color="ink", width=style.CTRL)
    c.point((a, fa), r=1.3)


@figure("n1-uniform-continuity", size=(FULL, 2.6), panels=2, share=False, aspect="auto", alt="Left: a parabola with three shaded boxes of the same width along it. Right: a hyperbola with three shaded boxes of the same height whose widths shrink as the boxes move towards the y-axis.")
def uniform(a, b):
    a.axes(0, 1.15, -0.3, 1.35, xlabel="x", ylabel="", xticks=[1], yticks=[1], origin=(0, 0))
    for p in (0.2, 0.55, 0.9):
        box(a, p, p * p, D1, E1)
    a.function(lambda x: x * x, 0, 1.05, color="accent")
    a.caption = r"$x^2$: the same $\delta$ everywhere"
    b.axes(0, 1.15, 0, 4.2, xlabel="x", ylabel="", xticks=[1], yticks=[1, 4])
    for p in (0.85, 0.5, 0.3):
        box(b, p, 1 / p, d2(p), E2)
    b.function(lambda x: 1 / x, 0.25, 1.1, color="accent")
    b.caption = r"$1/x$: $\delta$ shrinks near $0$"
