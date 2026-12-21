"""C4, Chapter 2, fig:cvxf-epigraph. The epigraph of a convex function and of a function that is not convex.

(a) f(x) = x^2/2 + 1/2 on [-2, 2]: the region above the parabola is convex. (b) g(x) = (x^2 - 1)^2, the double well:
the points (-1, 0) and (1, 0) lie in its epigraph, but the midpoint (0, 0) of the segment between them does not,
since g(0) = 1 > 0. The program checks these values."""

from mhb.figlib import FULL, figure


def f(x):
    return 0.5 * x * x + 0.5


def g(x):
    return (x * x - 1) ** 2


assert g(-1) == 0 and g(1) == 0 and g(0) == 1
YMAX = 2.6
N = 120

ALT = ("Two panels. (a) A parabola with its lowest point at height one half, and the region above it tinted. (b) A "
       "curve shaped like the letter W, with zeros at -1 and 1 and the height 1 at 0, and the region above it tinted. "
       "A dashed segment joins the two zeros; its midpoint, the origin, lies outside the tinted region.")


def epi(c, h, a, b, yticks=(1, 2)):
    xs = [a + (b - a) * i / N for i in range(N + 1)]
    pts = [(x, h(x)) for x in xs]
    c.view(a - 0.2, b + 0.4, -0.4, YMAX + 0.4)
    c.axes(a, b, 0, YMAX, xlabel="x", ylabel="", xticks=[-1, 1], yticks=list(yticks))
    c.region(pts + [(b, YMAX), (a, YMAX)], color="accent", k=0.88)
    c.curve(pts)


@figure("c4-cvxf-epigraph", size=(FULL, 2.3), panels=2, aspect="auto", alt=ALT)
def epigraph(a, b):
    epi(a, f, -2.0, 2.0)
    a.label((1.5, 2.3), r"\operatorname{epi} f", pos="center", size="footnotesize")
    a.caption = r"$f(x) = \frac12 x^2 + \frac12$, convex"
    epi(b, g, -1.6, 1.6, yticks=(2,))
    b.segment((-1, 0), (1, 0), color="ink", width=0.8, dash="dashed")
    b.point((-1, 0), color="ink")
    b.point((1, 0), color="ink")
    b.point((0, 0), color="ink", hollow=True)
    b.point((0, 1), label="g(0) = 1", pos="above right", color="accent")
    b.caption = r"$g(x) = (x^2 - 1)^2$, not convex"
