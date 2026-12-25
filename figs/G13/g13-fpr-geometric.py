"""G13, Chapter 4, fig:fpr-geometric. The scheme x^2 + y^2 = 0 over C, two lines, and over R, one curve.

The two lines are drawn as lines with the slopes 1/3 and -1/3. The conjugation is then the reflection at the horizontal
axis, and the map to the curve over R is the vertical projection.
"""

from mhb.figlib import FULL, figure

L, M, LOW, X = 3.6, 1 / 3, -2.35, -2.1

# the conjugation maps the point (t, it) of the line y = ix to the point (s, -is) of the line y = -ix with s the conjugate of t
for t in (1 + 2j, -0.5 + 1j):
    x, y = t.conjugate(), (1j * t).conjugate()
    assert x * x + y * y == 0 and y == -1j * x

ALT = ("Above, two lines that cross at one point, x + iy = 0 and x - iy = 0. A double arrow with the letter sigma "
       "joins a point of one line to a point of the other. Below, one line with two marked points, the origin and "
       "one more. Dashed vertical segments join the crossing point to the origin, and the two points that sigma "
       "exchanges to one point of the line below.")


@figure("g13-fpr-geometric", size=(FULL, 2.8), alt=ALT)
def geometric(c):
    c.curve([(-L, -M * L), (L, M * L)], width=1.2)
    c.curve([(-L, M * L), (L, -M * L)], width=1.2)
    c.curve([(-L, LOW), (L, LOW)], width=1.2)
    c.segment((X, M * X), (X, LOW), color="muted", width=0.5, dash="dashed")
    c.segment((0, 0), (0, LOW), color="muted", width=0.5, dash="dashed")
    c.arrow((X, M * X + 0.1), (X, -M * X - 0.1), color="ink", width=0.7, both=True)
    c.label((X, 0), r"\sigma", pos="left", gap=4)
    for y in (M * X, -M * X, LOW):
        c.point((X, y), color="ink", hollow=True, r=2.6)
    c.point((0, 0), color="ink", r=2.0)
    c.point((0, LOW), color="ink", r=2.0)
    c.label((L, M * L), "x + iy = 0", pos="right", size="footnotesize", gap=5)
    c.label((L, -M * L), "x - iy = 0", pos="right", size="footnotesize", gap=5)
    c.label((L, LOW), "x^2 + y^2 = 0", pos="right", size="footnotesize", gap=5)
    c.label((0, LOW), "(x, y)", pos="below", size="footnotesize", gap=5)
    c.label((-L, 0), r"X_{\mathbb{C}}", pos="left", gap=12)
    c.label((-L, LOW), "X", pos="left", gap=12)
