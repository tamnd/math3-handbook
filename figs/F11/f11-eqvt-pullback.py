"""F11, Chapter 3, fig:eqvt-pullback. The pullback of f = (0, 1, 1) and g = (1, 1, 0) from Fin(3) to Fin(2).

The points a of A = Fin(3) lie on the horizontal axis and the points b of B = Fin(3) on the vertical axis. The
grid has a hollow point at each (a, b) and a filled point where f(a) = g(b). The program computes the filled
points from f and g and checks the five pairs of the text and the count sum_c |f^-1(c)| |g^-1(c)| = 5. It marks
the column a = 1 and the points of B in the fiber of g over f(1), and checks that the filled points of the column
are exactly the marked points of B.
"""

from mhb.figlib import figure, tint

W, H = 3.6, 3.0
F, G = [0, 1, 1], [1, 1, 0]
PAIRS = [(a, b) for a in range(3) for b in range(3) if F[a] == G[b]]
assert PAIRS == [(0, 2), (1, 0), (1, 1), (2, 0), (2, 1)]
assert len(PAIRS) == sum(F.count(c) * G.count(c) for c in range(2))
COL = 1
FIBG = [b for b in range(3) if G[b] == F[COL]]
assert FIBG == [0, 1] and [b for (a, b) in PAIRS if a == COL] == FIBG
X0, Y0, D = 1.0, 0.75, 0.8


def pos(a, b):
    return (X0 + D * a, Y0 + D * b)


ALT = ("A grid of three columns a = 0, 1, 2 and three rows b = 0, 1, 2. Five points are filled: (0, 2), (1, 0), "
       "(1, 1), (2, 0) and (2, 1). The other four points are hollow. A band marks the column a = 1 with its two "
       "filled points, and the points 0 and 1 on the vertical axis are marked in the same color.")


@figure("f11-eqvt-pullback", size=(W, H), alt=ALT)
def pullback(c):
    c.view(0, W, 0, H)
    c.rounded_rect(X0 + D * COL - 0.22, Y0 - 0.22, X0 + D * COL + 0.22, Y0 + D * 1 + 0.22, 0.1, color="series2",
                   width=0.6, fill=tint("series2", 0.88))
    c.segment((X0 - 0.45, Y0 - 0.45), (X0 + 2 * D + 0.35, Y0 - 0.45), color="muted", width=0.5)
    c.segment((X0 - 0.45, Y0 - 0.45), (X0 - 0.45, Y0 + 2 * D + 0.35), color="muted", width=0.5)
    for a in range(3):
        c.point((X0 + D * a, Y0 - 0.45), str(a), pos="below", color="series2" if a == COL else "muted",
                size="footnotesize")
    for b in range(3):
        c.point((X0 - 0.45, Y0 + D * b), str(b), pos="left", color="series2" if b in FIBG else "muted",
                size="footnotesize")
    for a in range(3):
        for b in range(3):
            if (a, b) in PAIRS:
                c.point(pos(a, b), color="ink")
            else:
                c.point(pos(a, b), color="muted", hollow=True)
    c.label((X0 + D + 0.1, Y0 - 0.95), "A", pos="center", size="footnotesize", math=True)
    c.label((X0 - 0.95, Y0 + D), "B", pos="center", size="footnotesize", math=True)
