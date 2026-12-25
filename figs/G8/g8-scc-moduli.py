"""G8, Chapter 10, fig:scc-moduli.

The domain D: |Re z| <= 1/2, |z| >= 1, in the upper half plane. The dashed lines are the images of its sides under the products of at
most 5 of the maps z + 1, z - 1 and -1/z. They are arcs of circles with the centre on the real axis, or vertical lines. Only the
images that reach the height 0.3 are drawn.
"""

import cmath
import math

from mhb.figlib import FULL, figure

RHO = cmath.exp(1j * math.pi / 3)
TOP = 60j
SIDES = [(RHO, 0.5 + TOP), (RHO - 1, -0.5 + TOP), (RHO, RHO - 1)]


def geodesic(z, w, n=50):
    if abs(z.real - w.real) < 1e-9:
        return [z, w]
    c = (abs(z) ** 2 - abs(w) ** 2) / (2 * (z.real - w.real))
    s, t = cmath.phase(z - c), cmath.phase(w - c)
    return [c + cmath.rect(abs(z - c), s + (t - s) * k / n) for k in range(n + 1)]


def images():
    seen, layer = {}, [(1, 0, 0, 1)]
    done = set(layer)
    for _ in range(6):
        new = []
        for p, q, r, s in layer:
            for z, w in SIDES:
                u, v = ((p * x + q) / (r * x + s) for x in (z, w))
                key = tuple(sorted((round(x.real, 5), round(x.imag, 5)) for x in (u, v)))
                if max(x.imag for x in geodesic(u, v)) > 0.3 and max(abs(u.real), abs(v.real)) < 2.1:
                    seen.setdefault(key, (u, v))
            for m in ((p, p + q, r, r + s), (p, q - p, r, s - r), (q, -p, s, -r)):
                if m not in done and tuple(-x for x in m) not in done:
                    done.add(m)
                    new.append(m)
        layer = new
    return list(seen.values())


P = 0.4 + 1.8j
assert abs(P.real) <= 0.5 and abs(P) >= 1 and abs(-1 / RHO - (RHO - 1)) < 1e-12
ALT = ("A strip that is closed below by an arc of the unit circle and open above. The points i and the two corners "
       "are marked. One arrow goes from the left side to the right side, and another one runs over the arc from left "
       "to right. Dashed arcs continue the pattern to the sides and below.")


def xy(zs):
    return [(z.real, z.imag) for z in zs]


@figure("g8-scc-moduli", size=(0.7 * FULL, 3.2), alt=ALT)
def picture(a):
    X, Y = 1.3, 2.25
    a.view(-X, X, -0.16, Y)
    bottom = geodesic(RHO - 1, RHO)
    a.region(xy([-0.5 + 1j * Y, *bottom, 0.5 + 1j * Y]), color="series1", k=0.8)
    for z, w in images():
        pts = geodesic(z, w)
        a.path(xy([complex(x.real, min(x.imag, Y)) for x in pts]), color="muted", width=0.6, dash="densely dashed")
    a.path([(-X, 0), (X, 0)], color="ink", width=0.7)
    for x in (-0.5, 0.5):
        a.path([(x, RHO.imag), (x, Y)], color="series1", width=1.4)
    a.path(xy(bottom), color="series1", width=1.4)
    a.arrow((-0.5, 1.42), (0.5, 1.42), color="ink", width=0.9)
    a.label((0, 1.42), "z + 1", pos="above", size="footnotesize")
    a.path(xy([1.1 * cmath.exp(1j * math.radians(t)) for t in range(112, 67, -4)]), color="ink", width=0.9, arrow="->")
    a.label((0, 1.1), r"-\frac{1}{z}", pos="above", size="footnotesize", gap=2)
    a.point((0, 1), "i", pos="below")
    a.point((RHO.real, RHO.imag))
    a.point((-RHO.real, RHO.imag))
    a.label((0.68, 1.12), r"e^{i\pi/3}", pos="center")
    a.label((-0.69, 1.12), r"e^{2\pi i/3}", pos="center")
    a.point((P.real, P.imag), "0.4 + 1.8i", pos="left", size="footnotesize", color="series2")
    a.label((-0.3, 1.95), "D", pos="center", color="series1", size="normalsize")
    for x in (-1, 0, 1):
        a.label((x, 0), str(x), pos="below", size="footnotesize")
