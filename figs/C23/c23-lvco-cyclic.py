"""C23, Chapter 2, fig:lvco-cyclic. Two solutions of the May-Leonard system
x_i' = x_i (1 - x_i - alpha x_{i+1} - beta x_{i+2}) from (0.3, 0.2, 0.1), drawn in the triangle of the points x/S,
S = x_1 + x_2 + x_3, for (alpha, beta) = (0.8, 0.6) and (1.4, 0.8), as in ex:lvco-cyclic-three.

The program integrates with the Runge-Kutta method of order four and the step 1/100 up to t = 200, as the example
does, and draws the second solution up to t = 45, while it is still visibly inside. It checks the two end
states of the example: each coordinate 0.41667 for (0.8, 0.6), and (0.91397, 0.074405, 1.0539e-12) for (1.4, 0.8).
"""

import math

from mhb.figlib import figure

H = 0.01
CORNER = ((0.0, 0.0), (1.0, 0.0), (0.5, math.sqrt(3) / 2))


def field(al, be):
    def F(x):
        return [x[i] * (1 - x[i] - al * x[(i + 1) % 3] - be * x[(i + 2) % 3]) for i in range(3)]
    return F


def solve(al, be, tmax):
    F = field(al, be)
    x = [0.3, 0.2, 0.1]
    out = [x]
    for _ in range(int(round(tmax / H))):
        k1 = F(x)
        k2 = F([a + H / 2 * b for a, b in zip(x, k1)])
        k3 = F([a + H / 2 * b for a, b in zip(x, k2)])
        k4 = F([a + H * b for a, b in zip(x, k3)])
        x = [a + H / 6 * (b + 2 * c + 2 * d + e) for a, b, c, d, e in zip(x, k1, k2, k3, k4)]
        out.append(x)
    return out


def plane(x):
    s = sum(x)
    return (sum(x[i] * CORNER[i][0] for i in range(3)) / s, sum(x[i] * CORNER[i][1] for i in range(3)) / s)


IN = solve(0.8, 0.6, 200)
OUT = solve(1.4, 0.8, 200)
assert all(abs(v - 1 / 2.4) < 5e-6 for v in IN[-1])
for got, want in zip(OUT[-1], (0.91397, 0.074405, 1.0539e-12)):
    assert abs(got - want) < 1e-3 * want, (got, want)

ALT = ("An equilateral triangle with the corners e1 at the lower left, e2 at the lower right and e3 at the top, and a "
       "dot at its centre. Two curves start at one point inside. One short curve bends and runs in to the centre. "
       "The other curve makes one wide turn outward, toward the edges of the triangle, and ends near e1.")


@figure("c23-lvco-cyclic", size=(3.2, 2.9), aspect="equal", alt=ALT)
def cyclic(c):
    c.polygon(list(CORNER), color="ink")
    c.curve([plane(x) for x in OUT[:4501:5]], color="series2")
    c.curve([plane(x) for x in IN[::5]], color="series1")
    c.point(plane(IN[0]))
    c.point(plane([1, 1, 1]))
    for p, name, pos in zip(CORNER, ("\\mathbf{e}_1", "\\mathbf{e}_2", "\\mathbf{e}_3"), ("left", "right", "above")):
        c.label(p, name, pos=pos, size="footnotesize")
