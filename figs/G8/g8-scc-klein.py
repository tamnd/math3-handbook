"""G8, Chapter 10, fig:scc-klein.

The Klein bottle K_{a,b} with a = 3 and b = 1.1: alpha(x, y) = (x + a/2, -y) and beta(x, y) = (x, y + b).
(a) The rectangle 0 <= x <= a/2, |y| <= b/2. (b) The rectangle 0 <= x <= a, |y| <= b/2 of the double cover, with a flag and its
image under alpha. Both parts have the same scale.
"""

from mhb.figlib import FULL, figure

A, B = 3.0, 1.1


def alpha(p):
    return (p[0] + A / 2, -p[1])


assert alpha((0, B / 2)) == (A / 2, -B / 2)
FLAG = [(0.55, 0.1), (0.55, 0.42), (0.9, 0.31), (0.55, 0.22)]
ALT = ("On the left a rectangle with arrows on its sides, where the arrows on the left and the right side point in opposite "
       "directions. On the right a rectangle twice as long with a flag in its left half and the reflected flag in its right half.")


def box(ax, w):
    ax.region([(0, -B / 2), (w, -B / 2), (w, B / 2), (0, B / 2)], color="muted", k=0.9)
    ax.path([(0, 0), (w, 0)], color="series1", width=1.4)
    for y in (-B / 2, B / 2):
        ax.path([(0, y), (w, y)], color="series2", width=1.4)
    for x in (0, w):
        ax.path([(x, -B / 2), (x, B / 2)], color="ink", width=1.1)


@figure("g8-scc-klein", size=(FULL, 1.7), panels=2, share=True, ratios=(1.15, 2), alt=ALT)
def picture(a, b):
    box(a, A / 2)
    a.arrow((0, 0.06), (0, 0.4), width=1.1)
    a.arrow((A / 2, -0.06), (A / 2, -0.4), width=1.1)
    for y in (-B / 2, B / 2):
        a.arrow((0.4, y), (0.92, y), color="series2", width=1.4)
    a.label((A / 4, 0), "y = 0", pos="above", color="series1", size="footnotesize")
    a.label((A / 4, B / 2), r"y = \frac{b}{2}", pos="above", color="series2", size="footnotesize", gap=4)
    a.label((A / 4, -B / 2), r"\frac{a}{2}", pos="below", gap=4)
    a.label((0, -0.2), "b", pos="left", gap=4)
    box(b, A)
    b.path([(A / 2, -B / 2), (A / 2, B / 2)], color="muted", width=0.8, dash="dashed")
    for flag in (FLAG, [alpha(p) for p in FLAG]):
        b.region(flag[1:], color="ink", k=0.4)
        b.path(flag, color="ink", width=1.0)
    b.label((A / 2, -B / 2), "a", pos="below", gap=4)
    b.label((A, 0.2), "b", pos="right", gap=4)
