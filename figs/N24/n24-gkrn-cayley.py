"""N24, Chapter 11, fig:gkrn-cayley. The map t(w) = (w - i)/(w + i) from the real line to the unit circle.

The program checks the images of -1, 0, 1 and i, the limits at both ends of the line, and that a point of the upper
half-plane goes into the disc.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def t(w):
    return (w - 1j) / (w + 1j)


MARKS = [(-1, 1j, "-1", "i"), (0, -1, "0", "-1"), (1, -1j, "1", "-i")]
for _w, _z, _, _ in MARKS:
    assert abs(t(_w) - _z) < 1e-12
assert abs(t(1j)) < 1e-12 and abs(t(1e9) - 1) < 1e-8 and abs(t(-1e9) - 1) < 1e-8
assert all(abs(t(complex(x, y))) < 1 for x in (-3, -0.4, 0, 2) for y in (0.01, 0.5, 4))
_a = [cmath.phase(t(w)) % (2 * math.pi) for w in (-50, -3, -1, 0, 1, 3, 50)]
assert _a == sorted(_a)                                        # positive direction

ALT = ("Left: the plane of omega with the upper half shaded. On the real line dots at -1, 0 and 1, and at both ends the names minus "
       "infinity and infinity. A dot at i. Right: the unit circle with a shaded inside. The points 1, i, -1 and -i are "
       "marked with the names of their originals, and 0 is the image of i.")


@figure("n24-gkrn-cayley", size=(FULL * 0.85, 2.3), panels=2, alt=ALT)
def cayley(left, right):
    left.view(-2.3, 2.3, -1.65, 1.75)
    left.region([(-1.9, 0), (1.9, 0), (1.9, 1.5), (-1.9, 1.5)], color="series1", k=0.86)
    left.arrow((-1.9, 0), (1.95, 0), color="ink", width=1.1)
    for w, _, name, _ in MARKS:
        left.point((w, 0), color="series2", r=2.0)
        left.label((w, 0), name, pos="below", size="footnotesize", gap=4)
    left.label((-1.9, 0), r"-\infty", pos="below", size="footnotesize", gap=4)
    left.label((1.9, 0), r"\infty", pos="below", size="footnotesize", gap=4)
    left.point((0, 1), color="ink", r=1.8)
    left.label((0, 1), "i", pos="right", size="footnotesize", gap=3)
    left.label((-1.6, 1.2), r"\omega", pos="center", size="footnotesize")
    right.view(-2.3, 2.3, -1.65, 1.75)
    pts = [(math.cos(a), math.sin(a)) for a in (2 * math.pi * i / 180 for i in range(180))]
    right.region(pts, color="series1", k=0.86)
    right.polyline(pts + pts[:1], color="ink", width=1.1)
    for a in (0.8, 0.8 + math.pi):
        right.arrow((math.cos(a), math.sin(a)), (math.cos(a + 0.08), math.sin(a + 0.08)), color="ink", width=1.1)
    for w, z, name, image in MARKS:
        z = complex(z)
        right.point((z.real, z.imag), color="series2", r=2.0)
        right.label((z.real, z.imag), f"{image} = t({name})", pos={1j: "above", -1: "left", -1j: "below"}[z],
                    size="footnotesize", gap=4)
    right.point((1, 0), color="series2", r=2.0)
    right.label((1, 0), r"1 = t(\pm\infty)", pos="right", size="footnotesize", gap=4)
    right.point((0, 0), color="ink", r=1.8)
    right.label((0, 0), "0 = t(i)", pos="below", size="footnotesize", gap=4)
