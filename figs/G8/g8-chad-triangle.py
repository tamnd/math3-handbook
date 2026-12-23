"""G8, Chapter 8, fig:chad-triangle.

(a) A triangle x, y, z of the hyperbolic plane with the sides d(x, y) = 3, d(x, z) = 2.8 and d(y, z) = 3.2, and the chord
from the middle a of xy to the point b at 3/5 of the way from x to z. (b) The plane triangle with the same sides and the
chord between the points with the same distances on the sides. Both panels have their own scale.

The angle at x comes from the hyperbolic cosine law. The program checks the three sides, and prints the chords and the
angles.
"""

import cmath
import math

from g8chadkit import Disc, along, at, dist, move
from mhb.figlib import FULL, figure

C, B, A = 3.0, 2.8, 3.2
S, T = 0.5, 0.6


def hang(a, b, c):
    """The hyperbolic angle opposite a."""
    return math.acos((math.cosh(b) * math.cosh(c) - math.cosh(a)) / (math.sinh(b) * math.sinh(c)))


def pang(a, b, c):
    return math.acos((b * b + c * c - a * a) / (2 * b * c))


X, Y, Z = 0j, at(C, 0), at(B, math.degrees(hang(A, B, C)))
assert abs(dist(Y, Z) - A) < 1e-9
m = along(along(Y, Z, 0.5), X, 0.36)
X, Y, Z = (move(-m, w) for w in (X, Y, Z))
turn = cmath.rect(1, -math.pi / 2 - cmath.phase((X + Y) / 2))
X, Y, Z = (turn * w for w in (X, Y, Z))
PA, PB = along(X, Y, S), along(X, Z, T)
x, y, z = 0j, complex(C), cmath.rect(B, pang(A, B, C))
pa, pb = S * y, T * z
assert abs(abs(y - z) - A) < 1e-12 and dist(PA, PB) < abs(pa - pb)
print("chords", round(dist(PA, PB), 4), round(abs(pa - pb), 4))
deg = [[round(math.degrees(f(*s)), 2) for s in ((A, B, C), (B, C, A), (C, A, B))] for f in (hang, pang)]
print("angles at x, y, z", deg, [round(sum(d), 2) for d in deg])
ALT = ("On the left a triangle in a disc with sides that bend inwards, and a segment between two of its sides. On the right "
       "a triangle with straight sides and a longer segment between the same two sides.")


@figure("g8-chad-triangle", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.15), share=False, alt=ALT)
def picture(a, b):
    d = Disc(a)
    for p, q in ((X, Y), (Y, Z), (Z, X)):
        d.seg(p, q, color="ink", width=1.2)
    d.seg(PA, PB, color="series2", width=1.3)
    d.dot(X, "x", pos="left")
    d.dot(Y, "y", pos="right")
    d.dot(Z, "z", pos="above")
    d.dot(PA, "a", pos="below")
    d.dot(PB, "b", pos="left")
    e = Disc(b, rim=False)
    b.path([(w.real, w.imag) for w in (x, y, z)], closed=True, color="ink", width=1.2)
    b.path([(pa.real, pa.imag), (pb.real, pb.imag)], color="series2", width=1.3)
    e.dot(x, r"\bar{x}", pos="left")
    e.dot(y, r"\bar{y}", pos="right")
    e.dot(z, r"\bar{z}", pos="above")
    e.dot(pa, r"\bar{a}", pos="below")
    e.dot(pb, r"\bar{b}", pos="left")
