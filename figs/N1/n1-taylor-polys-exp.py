"""N1, Chapter 9, fig:tay-polys-exp. The exponential and its Taylor polynomials of degree 1 to 5 at 0.

The graph of exp on [-3, 2.5] in ink, and T_1, ..., T_5 in the accent, each cut where it leaves the window.
T_1 and T_2 carry their labels at the right end, the others at the left end, where T_1 and T_3 meet.
The program checks that T_n(x) < exp(x) for x > 0 and that the error at x = 1 is less than 3/(n + 1)!.
"""

from math import exp, factorial

from mhb.figlib import WIDE, figure, style

X0, X1, Y0, Y1 = -3, 2.5, -2.2, 8


def taylor(n):
    return lambda x: sum(x**k / factorial(k) for k in range(n + 1))


def inside(f, x0, x1, n=1200):
    """The points of the graph of f on [x0, x1] that lie in the window, as one piece around 0."""
    pts = [(x0 + (x1 - x0) * i / n, f(x0 + (x1 - x0) * i / n)) for i in range(n + 1)]
    return [p for p in pts if Y0 <= p[1] <= Y1]


for n in range(1, 6):
    T = taylor(n)
    assert all(T(x) < exp(x) for x in (0.1, 0.5, 1, 2))
    assert 1 / factorial(n + 1) < exp(1) - T(1) < 3 / factorial(n + 1)
    xs = [p[0] for p in inside(T, X0, X1)]
    assert all(abs(b - a) < 0.01 for a, b in zip(xs, xs[1:]))


@figure("n1-taylor-polys-exp", size=(WIDE, 2.7), aspect="auto", alt="A rising exponential curve and five polynomial curves that agree with it near the origin and turn away from it further left and further right; the higher the degree, the longer the polynomial follows the curve.")
def polys_exp(a):
    a.axes(X0 - 0.2, X1 + 0.5, Y0 - 0.3, Y1 + 0.3, xticks=[-2, -1, 0, 1, 2], yticks=[0, 2, 4, 6], origin=(0, Y0 - 0.3))
    for u, v in ((X0 - 0.2, -0.2), (0, X1 + 0.5)):
        a.segment((u, 0), (v, 0), color="muted", width=style.CTRL, dash="dashed")
    for n in range(1, 6):
        pts = inside(taylor(n), X0, X1)
        a.curve(pts, color="accent", width=style.VECTOR)
        end, pos = (pts[-1], "right") if n <= 2 else (pts[0], "left")
        a.label(end, f"T_{n}", pos=pos, size="footnotesize", color="accent")
    a.function(exp, X0, 2.08, color="ink", width=style.CURVE)
    a.label((2.08, exp(2.08)), r"\exp", pos="left", size="footnotesize")
