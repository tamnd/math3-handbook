"""N1, Chapter 9, fig:tay-polys-sin. The sine and its Taylor polynomials of degree 1, 3, 5, 7 and 9 at 0.

The graph of sin on [-7, 7] in ink, and the polynomials in the accent, each cut where it leaves the window. The
program checks the error bound |x|^(n+2)/(n+2)! of T_n at a few points.
"""

from math import factorial, pi, sin

from mhb.figlib import FULL, figure, style

X0, X1, Y0, Y1 = -7, 7, -2.4, 2.4
DEGREES = (1, 3, 5, 7, 9)


def taylor(n):
    return lambda x: sum((-1) ** m * x ** (2 * m + 1) / factorial(2 * m + 1) for m in range((n - 1) // 2 + 1))


def inside(f, n=2400):
    pts = [(X0 + (X1 - X0) * i / n, f(X0 + (X1 - X0) * i / n)) for i in range(n + 1)]
    return [p for p in pts if Y0 <= p[1] <= Y1]


for n in DEGREES:
    T = taylor(n)
    for x in (0.5, 1, 2, 4, 6):
        assert abs(sin(x) - T(x)) <= abs(x) ** (n + 2) / factorial(n + 2) + 1e-15
    xs = [p[0] for p in inside(T)]
    assert all(abs(b - a) < 0.01 for a, b in zip(xs, xs[1:])), n
assert abs(sin(pi) - taylor(9)(pi)) < 0.01


@figure("n1-taylor-polys-sin", size=(FULL, 2.3), aspect="auto", alt="A sine wave over two periods, and five odd polynomial curves through the origin; each follows the wave for a while and then leaves the picture upward or downward, the higher degrees later.")
def polys_sin(a):
    a.axes(X0 - 0.3, X1 + 0.3, Y0, Y1, xticks=[-6, -3, 3, 6], xticklabels=["-6", "", "", ""], yticks=[-1, 1], zero="")
    a.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    a.label((6, 0), "6", pos="above", size="footnotesize", gap=2.6)
    a.label((-3, 0), "-3", pos="above", size="footnotesize", gap=2.6)
    a.label((3, 0), "3", pos="below left", size="footnotesize", gap=2.6)
    a.function(sin, X0, X1, color="ink", width=style.CURVE)
    for n in DEGREES:
        pts = inside(taylor(n))
        a.curve(pts, color="accent", width=style.VECTOR)
        end = pts[-1]
        a.label(end, f"T_{n}", pos="right" if end[0] < X1 - 0.01 else "above", size="footnotesize", color="accent")
