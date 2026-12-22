"""T2, Chapter 10, fig:dzet-cone. The cone F for Q(sqrt 2), the lattice of Z[sqrt 2] and the associates of 3 + sqrt 2.

The unit e = 1 + sqrt 2 is fundamental, and F is the set with 1 <= |x1/x2| < e^2. The program checks that exactly two of
the associates of 3 + sqrt 2 lie in F, and that the area of the part with |x1 x2| <= 1 is 4 log e.
"""

import math

from mhb.figlib import figure

R2 = math.sqrt(2)
E = 1 + R2


def embed(a, b):
    return a + b * R2, a - b * R2


def in_cone(p):
    return 1 <= abs(p[0] / p[1]) < E * E


def times_unit(z, k):                                  # z times e^k in coordinates (a, b)
    a, b = z
    for _ in range(abs(k)):
        a, b = (a + 2 * b, a + b) if k > 0 else (-a + 2 * b, a - b)
    return a, b


ASSOC = [(s * a, s * b) for k in range(-8, 9) for a, b in [times_unit((3, 1), k)] for s in (1, -1)]
assert all(abs(a * a - 2 * b * b) == 7 for a, b in ASSOC) and len(set(ASSOC)) == 34
assert sorted(z for z in ASSOC if in_cone(embed(*z))) == [(-3, -1), (3, 1)]
STEPS = 20000                                          # area in the first quadrant: x2 = t from the ray to the hyperbola
area = sum((min(1 / t, E * E * t) - t) * 1.0 / STEPS for t in [(k + 0.5) / STEPS for k in range(STEPS)])
assert abs(4 * area - 4 * math.log(E)) < 1e-3

X, Y = 6.6, 4.4
LATTICE = [p for a in range(-9, 10) for b in range(-7, 8) for p in [embed(a, b)] if abs(p[0]) < X and abs(p[1]) < Y]
MARKED = [z for z in ASSOC if abs(embed(*z)[0]) < X and abs(embed(*z)[1]) < Y]
assert sorted(MARKED) == [(-3, -1), (-1, 2), (1, -2), (3, 1)]

ALT = ("The plane with the axes x1 and x2. Two pairs of opposite sectors near the horizontal axis are shaded, and their "
       "parts near 0 are darker and end at hyperbolas. Dots mark a lattice. Four larger dots belong to one ideal: alpha "
       "and -alpha lie in the shaded sectors, and the two others lie near the vertical axis.")


@figure("t2-dzet-cone", size=(3.75, 2.75), alt=ALT)
def plot(c):
    c.view(-X, X + 0.6, -Y, Y + 0.5)
    low = X / E ** 2
    for sx in (1, -1):
        for sy in (1, -1):
            c.region([(0, 0), (sx * X, sy * low), (sx * X, sy * Y), (sx * Y, sy * Y)], color="accent", k=0.86)
            top = [(sx * u, sy / u) for u in [1 + (E - 1) * k / 24 for k in range(25)]]
            c.region([(0, 0)] + top, color="accent", k=0.55)
            c.segment((0, 0), (sx * Y, sy * Y), color="accent", width=0.8)
            c.segment((0, 0), (sx * X, sy * low), color="accent", width=0.8, dash="dashed")
    c.arrow((-X, 0), (X + 0.4, 0), color="ink", width=0.5)
    c.arrow((0, -Y), (0, Y + 0.3), color="ink", width=0.5)
    c.label((X + 0.4, 0), "x_1", pos="below left", size="footnotesize")
    c.label((0, Y + 0.3), "x_2", pos="below left", size="footnotesize")
    for p in LATTICE:
        c.point(p, color="muted", r=1.1)
    names = {(3, 1): (r"\alpha", "below right"), (-3, -1): (r"-\alpha", "above left"),
             (-1, 2): (r"\alpha\varepsilon^{-1}", "right"), (1, -2): (r"-\alpha\varepsilon^{-1}", "left")}
    for z in MARKED:
        c.point(embed(*z), color="ink", r=2.6)
        c.label(embed(*z), names[z][0], pos=names[z][1], size="footnotesize", halo=True)
    c.label((5.9, 2.6), "F", pos="center", size="footnotesize")
    c.label((1.22, 0.55), "F_1", pos="center", size="footnotesize")
