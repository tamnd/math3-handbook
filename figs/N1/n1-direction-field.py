"""N1, Chapter 17, fig:ode-direction-field. The direction field of y' = y - x and six solutions.

At each point of a grid with the step 1/2 the figure draws a short segment with the slope y - x. The curves are
the solutions y = x + 1 + C e^x for C = -1, -1/2, -0.1, 0, 0.1, 1/2. The method: the segments are unit
vectors (1, s) / sqrt(1 + s^2) scaled to a fixed length, so that steep and flat segments have the same length.
The program checks with a central difference that each curve satisfies y' = y - x, and that the line y = x + 1
(C = 0) has the slope 1 = y - x everywhere on it.
"""

import math

from mhb.figlib import WIDE, figure, style

CS = (-1, -0.5, -0.1, 0, 0.1, 0.5)
X0, X1, Y0, Y1 = -3, 2.5, -2.5, 3.5


def sol(c):
    return lambda x: x + 1 + c * math.exp(x)


def x_end(c):
    """The right end of a curve: X1, or the x where a falling curve leaves the field at y = Y0."""
    f = sol(c)
    if f(X1) >= Y0:
        return X1
    a, b = 0.0, X1
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if f(m) > Y0 else (a, m)
    return a


for c in CS:
    f = sol(c)
    for k in range(-30, 26):
        x, d = k / 10, 1e-5
        assert abs((f(x + d) - f(x - d)) / (2 * d) - (f(x) - x)) < 1e-6
assert all(abs(sol(0)(x) - x - 1) < 1e-15 for x in (-2, 0, 2))

ALT = ("A grid of short segments whose slope at (x, y) is y - x: flat along the line y = x, steep far from it. "
       "Six solution curves follow the segments. The line y = x + 1 runs through the middle; the curves above it "
       "turn up steeply to the right, the curves below it turn down.")


@figure("n1-direction-field", size=(WIDE, 2.6), alt=ALT)
def direction_field(c):
    c.view(X0 - 0.7, X1 + 1.3, Y0 - 0.6, Y1 + 0.3)
    c.axes(X0 - 0.25, X1, Y0 - 0.25, Y1, xlabel="x", ylabel="y", xticks=[-2, -1, 0, 1, 2],
           yticks=[-2, -1, 0, 1, 2, 3], origin=(X0 - 0.25, Y0 - 0.25))
    half = 0.16
    for i in range(int(2 * X0), int(2 * X1) + 1):
        for j in range(int(2 * Y0), int(2 * Y1) + 1):
            x, y = i / 2, j / 2
            s = y - x
            n = math.hypot(1, s)
            dx, dy = half / n, half * s / n
            c.segment((x - dx, y - dy), (x + dx, y + dy), color="muted", width=style.CONSTR)
    for cc in CS:
        col = "accent" if cc == 0 else "ink"
        w = style.CURVE if cc == 0 else style.VECTOR
        c.function(sol(cc), X0, x_end(cc), n=300, color=col, width=w)
    c.label((X1, X1 + 1), "y = x + 1", pos="right", color="accent", size="footnotesize")
