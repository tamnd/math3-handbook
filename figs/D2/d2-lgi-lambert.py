"""D2, Chapter 12, fig:lgi-lambert. The real branches of the Lambert W function and the partial sums of its series.

The method: the program draws the curve x = w e^w as the points (w e^w, w), for w from -1 to 0.75 (the upper branch)
and for w from -4 to -1 (the lower branch), which meet at (-1/e, -1). It computes the partial sums S_N(x) of
sum (-n)^(n-1) x^n/n! for N = 4 and N = 12, and W(x) on the upper branch by Newton's method. It checks that S_12 is
within 0.002 of W at x = 0.25 and x = -0.25, inside the radius 1/e, more than 1 away at x = 0.6, and
farther from W than S_4 at x = 0.5, outside the radius.
The sums are dashed (N = 4) and dotted (N = 12) and cut off outside the frame; the lines x = -1/e and x = 1/e are grey.
"""

import math

from mhb.figlib import WIDE, figure, style

E1 = 1 / math.e
X0, X1, Y0, Y1 = -0.6, 1.6, -4.0, 1.5


def W(x):
    w = 0.0 if x < 1 else math.log(x)
    for _ in range(100):
        w -= (w * math.exp(w) - x) / ((w + 1) * math.exp(w))
    return w


def S(x, N):
    return sum((-n) ** (n - 1) * x ** n / math.factorial(n) for n in range(1, N + 1))


for x in (0.25, -0.25):
    assert abs(S(x, 12) - W(x)) < 0.002
assert abs(S(0.6, 12) - W(0.6)) > 1 and abs(S(0.5, 12) - W(0.5)) > abs(S(0.5, 4) - W(0.5))
UPPER = [(w * math.exp(w), w) for w in [-1 + 1.75 * i / 200 for i in range(201)]]
LOWER = [(w * math.exp(w), w) for w in [-4 + 3 * i / 200 for i in range(201)]]
assert abs(UPPER[0][0] + E1) < 1e-12 and UPPER[-1][0] < X1


def pieces(N):
    out, cur = [], []
    for i in range(401):
        x = X0 + (X1 - X0) * i / 400
        y = S(x, N)
        if Y0 <= y <= Y1:
            cur.append((x, y))
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


ALT = ("A chart with x from -0.6 to 1.6 across and w from -4 to 1.5 up. A blue curve, the upper branch, rises from the point "
       "(-1/e, -1) through the origin to about (1.6, 0.75). An orange curve, the lower branch, falls from (-1/e, -1) toward "
       "w = -4 near x = -0.07. A dashed and a dotted curve, the partial sums of the series up to x^4 and x^12, follow the blue curve "
       "between the grey vertical lines at x = -1/e and x = 1/e and bend away sharply outside them.")


@figure("d2-lgi-lambert", size=(WIDE, 2.8), aspect="auto", alt=ALT)
def lambert(c):
    c.axes(X0, X1, Y0, Y1, xlabel="x", ylabel="w", xticks=[-0.5, 0.5, 1, 1.5], yticks=[-4, -3, -2, -1, 1],
           over=0.1)
    for x in (-E1, E1):
        c.segment((x, Y0), (x, Y1), color="light", width=style.GRID)
    for N, dash in ((4, "dashed"), (12, "dotted")):
        for pc in pieces(N):
            c.polyline(pc, color="ink", width=style.VECTOR, dash=dash)
    c.polyline(UPPER, color="series1", width=style.CURVE)
    c.polyline(LOWER, color="series2", width=style.CURVE)
    c.point((-E1, -1.0), r=1.5)
    c.label((1.12, -0.85), "S_4", pos="center", size="footnotesize")
    c.label((0.48, -2.3), "S_{12}", pos="center", size="footnotesize")
