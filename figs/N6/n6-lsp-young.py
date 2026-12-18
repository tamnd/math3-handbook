"""N6, Chapter 8, fig:lsp-young. Young's inequality ab <= a^p/p + b^q/q as two areas.

The curve y = x^(p-1) with p = 3, so q = 3/2, and a = 1.2. The region under the curve over [0, a] has the area a^p/p
(blue, series1). The region to the left of the curve up to the height b has the area b^q/q (orange, series2).
Left: b = 1 < a^(p-1) = 1.44. Right: b = 2 > a^(p-1). The dashed rectangle [0, a] x [0, b] lies inside the union of
the two regions.

The program checks both areas against a count on a grid, and the inequality.
"""

from mhb.figlib import FULL, figure

P, Q, A = 3.0, 1.5, 1.2
BS = (1.0, 2.0)


def g(x):
    return x ** (P - 1)


def ginv(y):
    return y ** (1 / (P - 1))


N = 20000
under = sum(g(A * (i + 0.5) / N) for i in range(N)) * A / N
assert abs(under - A ** P / P) < 1e-6
for b in BS:
    left = sum(ginv(b * (i + 0.5) / N) for i in range(N)) * b / N
    assert abs(left - b ** Q / Q) < 1e-4
    assert A * b <= A ** P / P + b ** Q / Q
assert BS[0] < g(A) < BS[1]

ALT = ("Two panels with the curve y = x squared from the origin. In each, the region under the curve up to x = 1.2 is "
       "shaded blue, and the region between the y axis and the curve up to a height b is shaded orange. A dashed "
       "rectangle of width 1.2 and height b sits in the corner. Left: b = 1, and a blue piece sticks out above the "
       "rectangle. Right: b = 2, and an orange piece sticks out to the right of it.")


def panel(c, b):
    top = max(b, g(A)) + 0.15
    c.axes(0, 1.6, 0, 2.3, xlabel="x", ylabel="y", xticks=[A], xticklabels=["a"], yticks=[b], yticklabels=["b"],
           over=0.12)
    xs = [A * k / 200 for k in range(201)]
    c.region([(0, 0)] + [(x, g(x)) for x in xs] + [(A, 0)], color="series1", k=0.65)
    ys = [b * k / 200 for k in range(201)]
    c.region([(0, 0)] + [(ginv(y), y) for y in ys] + [(0, b)], color="series2", k=0.65)
    xmax = min(1.55, ginv(2.25))
    c.path([(k * xmax / 200, g(k * xmax / 200)) for k in range(201)], color="ink", width=1.1)
    c.path([(0, b), (A, b), (A, 0)], color="ink", width=0.8, dash="dashed")
    c.label((xmax, g(xmax)), "y = x^{p-1}", pos="right", size="footnotesize")
    assert top < 2.5


@figure("n6-lsp-young", size=(FULL * 0.85, 1.9), panels=2, aspect="auto", alt=ALT)
def young(left, right):
    panel(left, BS[0])
    left.caption = r"$b < a^{p-1}$"
    panel(right, BS[1])
    right.caption = r"$b > a^{p-1}$"
