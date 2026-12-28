"""G14, Chapter 2, fig:cech-criterion. A closed point P in an affine open set U and the smaller open set X_f."""

from math import cos, pi, sin

from mhb.figlib import FULL, figure

ALT = ("A large tinted oval X. Inside it a white oval U with a thin boundary. Inside U a smaller colored oval X_f "
       "around the point P. The tinted part outside U is Y, with the label f = 0. The point P has the label f(P) = 1.")


def oval(o, a, b, w=0.0, n=90):
    r = [1 + w * sin(3 * 2 * pi * k / n) for k in range(n + 1)]
    return [(o[0] + a * r[k] * cos(2 * pi * k / n), o[1] + b * r[k] * sin(2 * pi * k / n)) for k in range(n + 1)]


X, U, F = oval((0, 0), 4.6, 1.75, 0.03), oval((0.7, 0), 2.75, 1.25, 0.04), oval((0.95, 0.02), 1.5, 0.72, 0.05)


def within(p, a, b, o):
    return ((p[0] - o[0]) / a) ** 2 + ((p[1] - o[1]) / b) ** 2 < 1


assert all(within(p, 4.6 * 0.97, 1.75 * 0.97, (0, 0)) for p in U) and all(within(p, 2.75 * 0.96, 1.25 * 0.96, (0.7, 0)) for p in F)


@figure("g14-cech-criterion", size=(FULL, 2.0), alt=ALT)
def criterion(c):
    c.region(X[:-1], color="muted", k=0.82, edge="ink", width=0.9)
    c.region(U[:-1], color="muted", k=1.0, edge="ink", width=0.8)
    c.region(F[:-1], color="accent", k=0.82, edge="accent", width=1.2)
    c.point((0.95, 0), "P", pos="right", r=2.4)
    c.label((0.55, 0.42), "X_f", pos="center", color="accent")
    c.label((2.85, 0.0), "U", pos="center")
    c.label((-3.2, 0.35), r"Y = X \setminus U", pos="center")
    c.label((-3.2, -0.3), "f = 0", pos="center")
    c.label((0.95, -0.33), "f(P) = 1", pos="center", size="small")
    c.label((4.7, 0.9), "X", pos="right")
