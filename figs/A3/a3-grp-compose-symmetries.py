"""A3, Chapter 1, fig:grp-compose-symmetries. A rotation of a triangle followed by a reflection is a reflection.

The places 1, 2, 3 of the triangle are fixed in the plane, counterclockwise from the top. The rotation r turns by 120
degrees counterclockwise, and the reflection s is in the vertical axis, which stays where it is. The top row does r and
then s. The bottom row does the product sr at once: it is the reflection in the axis through the place 2. The program
composes the two permutations of the places, checks that sr has exactly one fixed place, and checks sr = r^2 s.
"""

import math

from mhb.figlib import FULL, figure, tint

N = 3
R = [(i + 1) % N for i in range(N)]
S = [(-i) % N for i in range(N)]
E = list(range(N))


def mul(p, q):
    return [p[q[i]] for i in range(N)]   # first q, then p


SR = mul(S, R)
FIX = [i for i in range(N) if SR[i] == i]
assert FIX == [1] and SR == mul(mul(R, R), S)

RAD = 0.62
ANG = [90 + 120 * i for i in range(N)]


def at(x0, y0, i, k=1.0):
    a = math.radians(ANG[i])
    return (x0 + k * RAD * math.cos(a), y0 + k * RAD * math.sin(a))


def inverse(p):
    q = [0] * N
    for i, x in enumerate(p):
        q[x] = i
    return q


def tri(c, x0, y0, p):
    c.polygon([at(x0, y0, i) for i in range(N)], fill=tint("series1", 0.9), color="ink", width=0.8)
    inv = inverse(p)
    for j in range(N):
        c.label(at(x0, y0, j, 1.38), str(inv[j] + 1), pos="center", size="footnotesize",
                color="series1" if inv[j] == 0 else "ink")


def axis(c, x0, y0, i):
    a = math.radians(ANG[i])
    u = (math.cos(a), math.sin(a))
    c.segment((x0 - 0.5 * RAD * u[0], y0 - 0.5 * RAD * u[1]), (x0 + 1.1 * RAD * u[0], y0 + 1.1 * RAD * u[1]),
              color="series2", width=0.8, dash="dashed")


ALT = ("Two rows of triangles with numbered corners. Top row: a starting triangle, a curved arrow for a turn by 120 "
       "degrees, the turned triangle with a dashed vertical axis, then the triangle after the reflection in that "
       "axis. Bottom row: the same starting triangle with a dashed axis through its lower left corner, and an arrow "
       "to the same final triangle, so the turn followed by the reflection is one reflection.")


@figure("a3-grp-compose-symmetries", size=(FULL, 2.6), alt=ALT)
def compose(c):
    xs = [0.0, 2.6, 5.2]
    tri(c, xs[0], 0, E)
    c.arc((xs[0], 0), 0.22, 90, 200, color="series2", width=0.7, arrow="->")
    tri(c, xs[1], 0, R)
    axis(c, xs[1], 0, 0)
    tri(c, xs[2], 0, SR)
    c.arrow((xs[0] + 0.9, 0), (xs[1] - 0.9, 0), label="r", pos="above", at=0.5)
    c.arrow((xs[1] + 0.9, 0), (xs[2] - 0.9, 0), label="s", pos="above", at=0.5)
    y = -2.0
    tri(c, xs[0], y, E)
    axis(c, xs[0], y, FIX[0])
    tri(c, xs[2], y, SR)
    c.arrow((xs[0] + 0.9, y), (xs[2] - 0.9, y), label="sr = r^2 s", pos="above", at=0.5)
