"""G13, Chapter 3, fig:schm-point-maps. Three test schemes with maps to a surface X: a point, a local scheme and a trait.

A filled dot is a closed point and a hollow dot is not closed. The program checks that the three curves pass through x and
that the curve of the trait passes through y and not through x.
"""

import math

from mhb.figlib import FULL, figure, tint

X0, X, Y = (6.6, 0.0), (6.2, 0.75), (6.5, -1.15)


def curve(p, slope, bend, a, b, n=40):
    return [(p[0] + s, p[1] + slope * s + bend * s * s) for s in (a + (b - a) * i / n for i in range(n + 1))]


CURVES = [curve(X, 0.05, 0.02, -1.9, 2.3), curve(X, 1.1, -0.1, -1.1, 0.85), curve(X, -1.1, 0.12, -0.85, 1.15)]
OTHER = curve(Y, 0.08, 0.05, -1.5, 1.7)
for pts in CURVES:
    assert min(math.dist(p, X) for p in pts) < 0.06
assert min(math.dist(p, Y) for p in OTHER) < 0.05 and min(math.dist(p, X) for p in OTHER) > 1


def blob(n=120):
    out = []
    for i in range(n):
        t = 2 * math.pi * i / n
        r = 1 + 0.05 * math.cos(3 * t + 0.6)
        out.append((X0[0] + 2.75 * r * math.cos(t), X0[1] + 2.05 * r * math.sin(t)))
    return out


ALT = ("On the left are three small schemes. The first is one dot, Spec kappa(x). The second is Spec O_(X,x): a filled dot joined "
       "to three hollow dots, which are joined to one hollow dot above. The third is the trait Spec R: a filled dot s joined to a "
       "hollow dot eta. On the right is a surface X with a point x and three curves through it, and another curve with a "
       "point y. An arrow goes from the first scheme to x, one from the second to a dashed circle around x, and one from the "
       "third to y and its curve.")


@figure("g13-schm-point-maps", size=(FULL, 2.6), alt=ALT)
def maps(c):
    c.path(blob(), color="muted", width=0.8, closed=True, fill=tint("accent", 0.88), layer=0)
    for pts in CURVES:
        c.curve(pts, width=1.0)
    c.curve(OTHER, width=1.0)
    c.circle(X, 0.42, color="ink", width=0.7, dash="dashed")
    c.point(X, color="ink", r=2.2)
    c.point(Y, color="ink", r=2.2)
    c.label((X[0] + 0.05, X[1] + 0.42), "x", pos="above", gap=3)
    c.label(Y, "y", pos="below", gap=5)
    c.label((X0[0] + 2.8, 1.0), "X", pos="right", gap=4)
    pale = tint("accent", 0.35)
    # the point
    c.point((0, 1.9), color="ink", r=2.2)
    c.label((-0.95, 1.9), r"\operatorname{Spec}\kappa(x)", pos="left", size="small")
    c.arrow((0.35, 1.9), (X[0] - 0.12, X[1] + 0.07), color="ink", width=0.7)
    # the local scheme
    for x in (-0.6, 0, 0.6):
        c.segment((0, -0.6), (x, 0.0), color=pale, width=1.0)
        c.segment((x, 0.0), (0, 0.6), color=pale, width=1.0)
        c.point((x, 0.0), color="accent", hollow=True, r=2.6)
    c.point((0, 0.6), color="accent", hollow=True, r=2.6)
    c.point((0, -0.6), color="ink", r=2.2)
    c.label((-0.95, 0.0), r"\operatorname{Spec}\mathcal{O}_{X, x}", pos="left", size="small")
    c.arrow((0.95, 0.0), (X[0] - 0.44, X[1] - 0.12), color="ink", width=0.7)
    # the trait
    c.segment((-0.5, -1.9), (0.5, -1.9), color=pale, width=1.4)
    c.point((-0.5, -1.9), color="ink", r=2.2)
    c.point((0.5, -1.9), color="accent", hollow=True, r=2.6)
    c.label((-0.5, -1.9), "s", pos="below", size="small", gap=5)
    c.label((0.5, -1.9), r"\eta", pos="below", size="small", gap=5)
    c.label((-0.95, -1.9), r"\operatorname{Spec} R", pos="left", size="small")
    c.arrow((0.95, -1.85), (Y[0] - 0.14, Y[1] - 0.05), color="ink", width=0.7)
