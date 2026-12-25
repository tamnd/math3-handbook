"""N9, Chapter 7, fig:psv-harmonics. The signs of the spherical harmonics of the degrees 0 to 3.

The function is P_l^{(m)}(x_3) Re (x_1 + i x_2)^m on the sphere, seen from the azimuth 20 and the elevation 25 degrees. The
sign changes at the zeros of the derivative P_l^{(m)} and at the zeros of cos(m phi). The program checks the zeros, and
checks for random directions on all ten spheres that the drawn cells have the sign of the function.
"""

import math
import random

from mhb.figlib import FULL, figure

AZ, EL = math.radians(20), math.radians(25)
P = [[1.0], [0.0, 1.0], [-0.5, 0.0, 1.5], [0.0, -1.5, 0.0, 2.5]]
ZEROS = {(1, 0): [0.0], (2, 0): [3 ** -0.5], (2, 1): [0.0], (3, 0): [0.0, 0.6 ** 0.5], (3, 1): [5 ** -0.5], (3, 2): [0.0]}


def derived(l, m):
    p = P[l]
    for _ in range(m):
        p = [i * a for i, a in enumerate(p)][1:]
    return p


def value(l, m, c):
    return sum(a * c ** i for i, a in enumerate(derived(l, m)))


def heights(l, m):
    z = ZEROS.get((l, m), [])
    out = sorted({s * v for v in z for s in (1, -1)})
    assert len(out) == l - m and all(abs(value(l, m, c)) < 1e-12 for c in out)
    return [-1.0, *out, 1.0]


def project(c, phi):
    """The point with the height c and the azimuth phi from the direction of the eye, seen by the eye."""
    s = math.sqrt(max(0.0, 1 - c * c))
    x, y = s * math.cos(phi), s * math.sin(phi)
    return y, c * math.cos(EL) - x * math.sin(EL)


def horizon(c):
    """The largest azimuth that the eye sees at the height c."""
    s = math.sqrt(max(0.0, 1 - c * c))
    if s < 1e-12:
        return math.pi if c > 0 else 0.0
    return math.acos(max(-1.0, min(1.0, -c * math.tan(EL) / s)))


def cells(l, m):
    """(c0, c1, a, b) for the positive cells, with the azimuth a < phi < b from the eye."""
    h = heights(l, m)
    out = []
    for i in range(len(h) - 1):
        up = value(l, m, (h[i] + h[i + 1]) / 2) > 0
        if m == 0:
            if up:
                out.append((h[i], h[i + 1], -math.pi, math.pi))
            continue
        for w in range(-3 * m, 3 * m + 1):
            a, b = math.pi * (2 * w - 1) / (2 * m) - AZ, math.pi * (2 * w + 1) / (2 * m) - AZ
            if (w % 2 == 0) == up and b > -math.pi and a < math.pi:
                out.append((h[i], h[i + 1], max(a, -math.pi), min(b, math.pi)))
    return out


def seen(c0, c1, a, b, n=60):
    """The visible part of a cell, as polygons."""
    t0, t1 = math.asin(c0), math.asin(c1)
    parts, left, right = [], [], []
    for i in range(n + 1):
        c = math.sin(t0 + (t1 - t0) * i / n)
        lo, hi = max(a, -horizon(c)), min(b, horizon(c))
        if hi > lo + 1e-9 or (left and hi > lo - 1e-9):
            left.append(project(c, lo))
            right.append((c, lo, hi))
        elif left:
            parts.append((left, right))
            left, right = [], []
    if left:
        parts.append((left, right))
    out = []
    for left, right in parts:
        def row(r, k=24):
            c, lo, hi = r
            return [project(c, lo + (hi - lo) * j / k) for j in range(k + 1)]
        out.append(row(right[0]) + [project(c, hi) for c, _, hi in right[1:]] + row(right[-1])[::-1] + left[::-1])
    return [p for p in out if len(right) > 1 or len(p) > 30]


random.seed(7)
for l in range(4):
    for m in range(l + 1):
        for _ in range(200):
            c, phi = random.uniform(-1, 1), random.uniform(-math.pi, math.pi)
            f = value(l, m, c) * math.cos(m * (phi + AZ))
            inside = any(c0 < c < c1 and a < phi < b for c0, c1, a, b in cells(l, m))
            assert (f > 0) == inside

ALT = ("Ten balls in four rows with one, two, three and four balls. The first column has only bands of constant height: "
       "no line, one circle, two circles, three circles. The last ball of each row has only lines through the poles, "
       "like the pieces of an orange. The others have both and look like a chessboard.")


@figure("n9-psv-harmonics", size=(FULL * 0.85, 3.55), aspect="equal", alt=ALT)
def harmonics(c):
    for l in range(4):
        y0 = -2.3 * l
        c.label((-1.35, y0), f"l = {l}", pos="left", size="footnotesize", gap=2)
        for m in range(l + 1):
            x0 = 2.6 * m
            c.circle((x0, y0), 1.0, color=None, fill="accent!12", layer=0)
            for cell in cells(l, m):
                for poly in seen(*cell):
                    c.region([(x0 + x, y0 + y) for x, y in poly], color="accent", k=0.45)
            c.circle((x0, y0), 1.0, color="ink", width=0.7)
    for m in range(4):
        c.label((2.6 * m, -2.3 * m + 1), f"m = {m}", pos="above", size="footnotesize", gap=3)
