"""G6, Chapter 9, fig:unfm-picard. The covering of C without 0 and 1 by the disc.

(a) The geodesic triangle with the corners e^(it), t = 210, 330 and 90 degrees, and its images under repeated reflections in the sides
of the triangles, as long as the straight triangle with the same corners has an area of at least 0.0007. The images of the first
triangle under an even number of reflections are shaded.
(b) The plane with the upper half shaded and 0 and 1 marked as missing.
The covering sends the first triangle to the upper half plane with the limits 0, 1 and infinity at its corners. The program checks
this with the function lambda = (theta_2/theta_3)^4 on the upper half plane H, whose triangle has the corners i infinity, 0 and 1:
lambda is real and in (0, 1), greater than 1, and negative on the three sides, and has positive imaginary part inside.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure


def lam(tau):
    q = cmath.exp(1j * math.pi * tau)
    t2 = 2 * cmath.exp(1j * math.pi * tau / 4) * sum(q ** (n * (n + 1)) for n in range(80))
    t3 = 1 + 2 * sum(q ** (n * n) for n in range(1, 80))
    return (t2 / t3) ** 4


for y in (0.3, 0.7, 1.5):
    a, c = lam(1j * y), lam(1 + 1j * y)
    assert abs(a.imag) < 1e-9 and 0 < a.real < 1 and abs(c.imag) < 1e-6 * abs(c) and c.real < 0
for t in (0.6, 1.5, 2.4):
    b = lam(0.5 + 0.5 * cmath.exp(1j * t))
    assert abs(b.imag) < 1e-6 * abs(b) and b.real > 1
for tau in (0.5 + 0.7j, 0.2 + 0.6j, 0.8 + 1.3j):
    assert lam(tau).imag > 0
assert abs(lam(8j)) < 1e-9 and abs(lam(0.05j) - 1) < 1e-9 and abs(lam(1 + 0.05j)) > 1e9

CUT = 0.0007


def circle(p, q):
    """Centre and radius of the circle orthogonal to the unit circle through p and q."""
    c = (p + q) / (1 + (p * q.conjugate()).real)
    return c, math.sqrt(abs(c) ** 2 - 1)


def area(t):
    return abs(((t[1] - t[0]).conjugate() * (t[2] - t[0])).imag) / 2


def reflect(z, p, q):
    c, r = circle(p, q)
    return c + r * r / (z - c).conjugate()


def side(p, q, n=40):
    c, r = circle(p, q)
    a, b = cmath.phase(p - c), cmath.phase(q - c)
    d = (b - a + math.pi) % (2 * math.pi) - math.pi
    return [c + r * cmath.exp(1j * (a + d * t)) for t in np.linspace(0, 1, n + 1)]


T0 = [cmath.exp(1j * math.radians(t)) for t in (210, 330, 90)]
TRI, SIDES = [], []
todo = [(T0, True, (0, 1, 2))]
while todo:
    t, even, free = todo.pop()
    TRI.append((t, even))
    for k in free:
        p, q = t[k], t[(k + 1) % 3]
        new = list(t)
        new[(k + 2) % 3] = reflect(t[(k + 2) % 3], p, q)
        assert abs(abs(new[(k + 2) % 3]) - 1) < 1e-9
        SIDES.append((p, q))
        if area(new) >= CUT:
            todo.append((new, not even, [j for j in range(3) if j != k]))
for t, even in TRI:
    # a reflection turns the order of the corners round
    s = ((t[1] - t[0]).conjugate() * (t[2] - t[0])).imag
    assert (s > 0) == even

ALT = ("Two panels. (a) The unit disc with a large shaded triangle in the middle, whose sides bend inwards and whose corners, marked 0, 1 "
       "and infinity, lie on the unit circle. On each side sits a smaller white triangle, then come smaller shaded ones, and so on to "
       "the edge. (b) A plane. The upper half is shaded. Small hollow circles on the real line mark 0 and 1.")


def xy(z):
    return (z.real, z.imag)


@figure("g6-unfm-picard", size=(FULL * 0.95, 2.4), panels=2, share=False, alt=ALT)
def plot(a, b):
    for t, even in TRI:
        q = [z for k in range(3) for z in side(t[k], t[(k + 1) % 3])[:-1]]
        if even:
            a.region([xy(z) for z in q], color="accent", k=0.68)
    for p, q in SIDES:
        a.path([xy(z) for z in side(p, q, 24)], color="ink", width=0.35)
    a.circle((0, 0), 1, color="ink", width=1.0)
    for z, s, pos in zip(T0, ("0", "1", r"\infty"), (210, 330, 90)):
        a.label(xy(z), s, pos=pos, size="footnotesize", gap=3)
    b.view(-1.1, 2.1, -1.3, 1.3)
    b.region([(-1.1, 0), (2.1, 0), (2.1, 1.3), (-1.1, 1.3)], color="accent", k=0.68)
    b.segment((-1.1, 0), (2.1, 0), color="ink", width=0.8)
    for x in (0, 1):
        b.point((x, 0), hollow=True, r=2.0)
        b.label((x, 0), str(x), pos="below", size="footnotesize", gap=5)
