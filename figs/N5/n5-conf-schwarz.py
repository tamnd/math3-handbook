"""N5, Chapter 9, fig:conf-schwarz.

The circles |z| = 0.3, 0.6, 0.9 and their images under f(z) = z (z + 0.5)/(1 + 0.5 z), which maps the unit disc into
itself with f(0) = 0. The largest values of |f| on the three circles are 0.209, 0.508 and 0.869, at the points r > 0,
and f'(0) = 0.5.

The method: the program samples each circle, checks that the largest |f| is attained at z = r and has the quoted value,
checks |f(z)| <= |z| as the Schwarz lemma says, and checks f'(0) by a difference quotient.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def f(z):
    return z * (z + 0.5) / (1 + 0.5 * z)


RS = (0.3, 0.6, 0.9)
MAXES = (0.209, 0.508, 0.869)
N = 720
for r, m in zip(RS, MAXES):
    pts = [r * cmath.exp(2j * math.pi * k / N) for k in range(N)]
    vals = [abs(f(z)) for z in pts]
    assert max(range(N), key=lambda k: vals[k]) == 0 and abs(vals[0] - m) < 5e-4
    assert all(v <= r + 1e-12 for v in vals)
assert abs((f(1e-7) - f(-1e-7)) / 2e-7 - 0.5) < 1e-9

ALT = ("The unit circle, three dashed circles of radius 0.3, 0.6 and 0.9, and three closed image curves inside them. "
       "Each image curve lies inside its dashed circle. The smallest one goes once around 0, and the two larger ones "
       "go twice around 0, with an inner loop.")


@figure("n5-conf-schwarz", size=(FULL * 0.5, 2.1), aspect="equal", alt=ALT)
def schwarz(c):
    c.view(-1.15, 1.25, -1.15, 1.15)
    c.circle((0, 0), 1, color="ink", width=1.0)
    for r in RS:
        c.circle((0, 0), r, color="muted", dash="dashed")
        pts = [f(r * cmath.exp(2j * math.pi * k / N)) for k in range(N + 1)]
        c.curve([(w.real, w.imag) for w in pts], color="accent", width=0.9)
    c.point((0, 0))
