"""C9, Chapter 10, fig:latw-babai. The nearest plane algorithm on the running lattice with two bases.

The target is t = (6, 4). The program runs Babai's nearest plane algorithm in exact arithmetic and asserts the
outputs (5, 4) for the good basis (1, 3), (3, -2) and (14, 9) for the bad basis (23, 14), (37, 23). It asserts the
sides of the boxes, |b_1^*| and |b_2^*|: 3.162 and 3.479 for the good basis, 26.926 and 0.409 for the bad one, and
that t lies in the box about each output, t - w = sum x_i b_i^* with |x_i| <= 1/2.
"""

from fractions import Fraction
from math import sqrt

from mhb.figlib import figure, style, tint

T = (Fraction(6), Fraction(4))
GOOD = ((1, 3), (3, -2))
BAD = ((23, 14), (37, 23))


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def star(b):
    b1, b2 = b
    m = Fraction(dot(b2, b1), dot(b1, b1))
    return (Fraction(b1[0]), Fraction(b1[1])), (b2[0] - m * b1[0], b2[1] - m * b1[1])


def nearest_plane(b, t):
    s = star(b)
    u = list(t)
    w = [0, 0]
    for i in (1, 0):
        c = round(dot(u, s[i]) / dot(s[i], s[i]))
        u = [u[0] - c * b[i][0], u[1] - c * b[i][1]]
        w = [w[0] + c * b[i][0], w[1] + c * b[i][1]]
    return tuple(w), s


W_GOOD, S_GOOD = nearest_plane(GOOD, T)
W_BAD, S_BAD = nearest_plane(BAD, T)
assert W_GOOD == (5, 4) and W_BAD == (14, 9)
SIDES = [sqrt(dot(v, v)) for v in S_GOOD + S_BAD]
assert all(abs(x - y) < 1e-3 for x, y in zip(SIDES, (3.162, 3.479, 26.926, 0.409)))
for w, s in ((W_GOOD, S_GOOD), (W_BAD, S_BAD)):
    d = (T[0] - w[0], T[1] - w[1])
    assert all(abs(dot(d, v) / dot(v, v)) <= Fraction(1, 2) for v in s)


def box(w, s):
    (p, q), (r, u) = [(float(v[0]) / 2, float(v[1]) / 2) for v in s]
    return [(w[0] + e * p + f * r, w[1] + e * q + f * u) for e, f in ((1, 1), (-1, 1), (-1, -1), (1, -1))]


def cross(c, p, h):
    """A cross of half-width h (in the units of the canvas) at p: the target."""
    for dx, dy in ((h, h), (h, -h)):
        c.segment((p[0] - dx, p[1] - dy), (p[0] + dx, p[1] + dy), color="ink", width=style.VECTOR)


ALT = ("Two panels of lattice dots with a target point marked by a cross at (6, 4). Left: grey parallel lines in "
       "the direction (1, 3), and an accent box of about 3.2 by 3.5 around the output (5, 4), which is next to "
       "the target. Right: a long thin accent box of about 27 by 0.4 in the direction (23, 14), around the output "
       "(14, 9), far from the target.")


@figure("c9-latw-babai", size=(4.6, 2.4), panels=2, share=False, ratios=(1, 1.45), alt=ALT)
def babai(a, b):
    a.view(1.5, 9.5, 0.5, 8.0)
    pts = [(x, y) for x in range(1, 11) for y in range(0, 9) if (y - 3 * x) % 11 == 0]
    for k in range(-2, 5):
        a.line((3 * k, -2 * k), (3 * k + 1, -2 * k + 3), color="muted", width=style.CONSTR)
    a.region(box(W_GOOD, S_GOOD), color="accent", k=0.8, edge="accent", width=style.CTRL)
    a.scatter(pts, color="ink", r=1.6)
    a.point(W_GOOD, color="accent", r=2.4)
    a.label(W_GOOD, "(5, 4)", pos="left", color="accent", size="footnotesize", halo=True, gap=3)
    cross(a, (6, 4), 0.16)
    a.label((6, 4), "t", pos="right", size="footnotesize", halo=True, gap=4)
    a.caption = "good basis"
    b.view(0.0, 28.0, 0.0, 18.5)
    pts = [(x, y) for x in range(0, 29) for y in range(0, 19) if (y - 3 * x) % 11 == 0]
    b.region(box(W_BAD, S_BAD), color="accent", k=0.6, edge="accent", width=style.CTRL)
    b.scatter(pts, color="ink", r=1.6)
    b.point(W_BAD, color="accent", r=2.4)
    b.label(W_BAD, "(14, 9)", pos="above left", color="accent", size="footnotesize", halo=True, gap=3)
    cross(b, (6, 4), 0.42)
    b.label((6, 4), "t", pos="below right", size="footnotesize", halo=True, gap=4)
    b.caption = "bad basis"
