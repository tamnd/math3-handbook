"""G4, Chapter 4, fig:pou-retraction.

The closed unit disc with a map g of it to itself, here g(x) = c + 0.45 R (x - c), with c = (-0.15, -0.1) and R the
rotation by 30 degrees; this g has a fixed point, but the picture only uses points x with g(x) != x. For three points x inside the
disc and one point x on the circle, it draws g(x) (hollow), x (filled) and the ray from g(x) through x up to the
point r(x) = x + t(x)(x - g(x)) of the circle, with t(x) from the formula in the proof of thm:pou-brouwer.

The program checks that g maps the disc into itself, that each r(x) lies on the circle to 1e-12, that t(x) >= 0,
that t(x) = 0, so r(x) = x, for the point x on the circle, and that no two of the four rays cross.
"""

import math

import numpy as np

from mhb.figlib import figure

ANG = math.radians(30)
ROT = np.array([[math.cos(ANG), -math.sin(ANG)], [math.sin(ANG), math.cos(ANG)]])
CEN = np.array([-0.15, -0.1])


def g(x):
    return CEN + 0.45 * ROT @ (x - CEN)


def t(x):
    u = x - g(x)
    xu, uu = x @ u, u @ u
    return (-xu + math.sqrt(xu * xu + uu * (1 - x @ x))) / uu


def r(x):
    return x + t(x) * (x - g(x))


assert max(np.linalg.norm(g(np.array([math.cos(s), math.sin(s)]))) for s in np.linspace(0, 2 * math.pi, 721)) < 1
INSIDE = [np.array(p) for p in ((0.45, 0.25), (-0.35, 0.5), (0.3, -0.6))]
EDGE = np.array([math.cos(math.radians(200)), math.sin(math.radians(200))])
for x in INSIDE + [EDGE]:
    assert np.linalg.norm(x - g(x)) > 0.2 and t(x) >= 0 and abs(np.linalg.norm(r(x)) - 1) < 1e-12
assert abs(t(EDGE)) < 1e-12


def cross(p, q, u, v):
    d = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return d(p, q, u) * d(p, q, v) < 0 and d(u, v, p) * d(u, v, q) < 0


RAYS = [(g(x), r(x)) for x in INSIDE + [EDGE]]
assert not any(cross(*RAYS[i], *RAYS[j]) for i in range(4) for j in range(i))

ALT = ("A closed disc. For three points x inside it, a hollow dot marks g(x), and an arrow runs from g(x) through "
       "the filled dot x to the point r(x) on the boundary circle. For one point x on the circle, the arrow from "
       "g(x) ends at x itself, so r(x) = x.")


@figure("g4-pou-retraction", size=(2.6, 2.6), alt=ALT)
def retraction(a):
    a.circle((0, 0), 1, color="ink", width=1.0, fill="muted!10")
    cols = ["series1", "series2", "series3", "series4"]
    for k, x in enumerate(INSIDE + [EDGE]):
        gx, rx = g(x), r(x)
        a.arrow(tuple(gx), tuple(rx), color=cols[k], width=0.9)
        a.point(tuple(gx), color=cols[k], hollow=True, r=2.0)
        a.point(tuple(x), color=cols[k], r=2.0)
        if k == 0:
            a.label(tuple(x), r"\mathbf{x}", pos="above left", color=cols[k])
            a.label(tuple(gx), r"g(\mathbf{x})", pos="below", color=cols[k])
            a.label(tuple(rx), r"r(\mathbf{x})", pos="above right", color=cols[k])
        if k == 3:
            a.label(tuple(x), r"r(\mathbf{x}) = \mathbf{x}", pos="left", color=cols[k])
    a.view(-1.75, 1.35, -1.2, 1.2)
