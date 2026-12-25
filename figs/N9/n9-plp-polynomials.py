"""N9, Chapter 3, fig:plp-polynomials. The zero sets on the unit sphere of three harmonic polynomials.

(a) x^2 - y^2 is 0 on the great circles in the planes x = y and x = -y. (b) 2z^2 - x^2 - y^2 is 0 at the heights
z = 1/sqrt(3) and z = -1/sqrt(3). (c) xyz is 0 on the great circles in the three coordinate planes. The sphere is seen
from far away in the direction EYE. The program checks that each polynomial is 0 on its circles, that its mean over
the sphere is 0 by a product rule, and that its second differences add up to 0.
"""

import math

from mhb.figlib import WIDE, figure

AZ, EL = math.radians(20), math.radians(24)
EYE = (math.cos(EL) * math.cos(AZ), math.cos(EL) * math.sin(AZ), math.sin(EL))
RIGHT = (-math.sin(AZ), math.cos(AZ), 0.0)
UP = (-math.sin(EL) * math.cos(AZ), -math.sin(EL) * math.sin(AZ), math.cos(EL))
N = 240


def dot(a, b):
    return sum(s * t for s, t in zip(a, b))


for a, b in ((EYE, RIGHT), (EYE, UP), (RIGHT, UP)):
    assert abs(dot(a, b)) < 1e-15


def ring(center, a, b, r=1.0):
    """The circle center + r (cos t a + sin t b)."""
    return [tuple(center[i] + r * (math.cos(2 * math.pi * k / N) * a[i] + math.sin(2 * math.pi * k / N) * b[i])
                  for i in range(3)) for k in range(N)]


H, Z = 1 / math.sqrt(2), 1 / math.sqrt(3)
EX, EY, EZ, O = (1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 0)
CASES = [
    (lambda x, y, z: x * x - y * y, [ring(O, (H, H, 0), EZ), ring(O, (H, -H, 0), EZ)], "$x^2 - y^2$"),
    (lambda x, y, z: 2 * z * z - x * x - y * y,
     [ring((0, 0, s * Z), EX, EY, math.sqrt(2 / 3)) for s in (1, -1)], "$2z^2 - x^2 - y^2$"),
    (lambda x, y, z: x * y * z, [ring(O, EX, EY), ring(O, EY, EZ), ring(O, EZ, EX)], "$xyz$"),
]
for p, rings, _ in CASES:
    for q in rings:
        assert all(abs(p(*w)) < 1e-12 and abs(dot(w, w) - 1) < 1e-12 for w in q)
    q, d = (0.3, -0.7, 0.4), 1e-3
    second = sum(p(*[q[i] + d * e[i] for i in range(3)]) + p(*[q[i] - d * e[i] for i in range(3)]) - 2 * p(*q)
                 for e in (EX, EY, EZ)) / d ** 2
    assert abs(second) < 1e-8
    # heights -g and g with weight 1 and 8 angles: exact up to the degree 3
    g = 1 / math.sqrt(3)
    mean = sum(p(math.sqrt(1 - g * g) * math.cos(math.pi * j / 4), math.sqrt(1 - g * g) * math.sin(math.pi * j / 4), t)
               for t in (g, -g) for j in range(8)) / 16
    assert abs(mean) < 1e-12

ALT = ("Three pictures of the unit sphere, seen a little from above. Left: two great circles through the poles cross at "
       "the poles. Middle: two horizontal circles of latitude, one above and one below the equator. Right: three "
       "great circles, the equator and two through the poles, at right angles to each other. Lines on the back "
       "are dashed.")


def flat(w):
    return (dot(w, RIGHT), dot(w, UP))


def draw(c, rings, caption):
    c.region([(math.cos(2 * math.pi * k / 180), math.sin(2 * math.pi * k / 180)) for k in range(180)],
             color="muted", k=0.92)
    c.circle((0, 0), 1, color="ink", width=0.6)
    for q in rings:
        front = [dot(w, EYE) >= 0 for w in q]
        start = next((i for i in range(N) if front[i] != front[i - 1]), 0)
        run = [q[start]]
        for i in range(start + 1, start + N + 1):
            w = q[i % N]
            run.append(w)
            if i == start + N or front[i % N] != front[(i - 1) % N]:
                if len(run) > 2:
                    seen = dot(run[len(run) // 2], EYE) >= 0
                    c.path([flat(v) for v in run], color="accent" if seen else "muted", width=1.1 if seen else 0.7,
                           dash="solid" if seen else "dashed")
                run = [w]
    c.caption = caption


@figure("n9-plp-polynomials", size=(WIDE * 1.05, 1.6), panels=3, aspect="equal", alt=ALT)
def polynomials(*panels):
    for c, (_, rings, caption) in zip(panels[0] if len(panels) == 1 else panels, CASES):
        draw(c, rings, caption)
