"""N2, Chapter 1, fig:rn-norm-equivalence.

The Euclidean unit disc between two squares of the max norm: the square |x|_inf <= 1 outside and the square
|x|_inf <= 1/sqrt 2 inside. These are |x|_inf <= |x| <= sqrt 2 |x|_inf.

The method: the program checks that the corners of the inner square lie on the unit circle, and that each point of
the circle lies between the two squares.
"""

import math

import numpy as np

from mhb.figlib import figure

r = 1 / math.sqrt(2)
INNER = [(r, r), (-r, r), (-r, -r), (r, -r)]
OUTER = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
assert all(abs(math.hypot(x, y) - 1) < 1e-12 for x, y in INNER)
for t in np.linspace(0, 2 * math.pi, 721):
    m = max(abs(math.cos(t)), abs(math.sin(t)))
    assert r - 1e-12 <= m <= 1 + 1e-12          # on the circle: 1/sqrt 2 <= |x|_inf <= 1
R = 1.4
ALT = ("Axes x and y. A shaded square with corners at (1, 1), (-1, 1), (-1, -1) and (1, -1). Inside it the unit "
       "circle, touching the middle of each side. Inside the circle a smaller square whose four corners lie on the "
       "circle, with half side 1 over the square root of 2.")


@figure("n2-norm-equivalence", size=(2.5, 2.5), alt=ALT)
def nested(c):
    c.view(-R, R, -R, R)
    c.region(OUTER, k=0.9)
    c.path(OUTER, color="accent", width=0.8, closed=True)
    c.circle((0, 0), 1, color="ink", width=1.2)
    c.region(INNER, k=0.7)
    c.path(INNER, color="accent", width=0.8, closed=True)
    c.arrow((-R, 0), (R, 0), color="muted", width=0.5)
    c.arrow((0, -R), (0, R), color="muted", width=0.5)
    c.label((R, 0), "x", pos="below left")
    c.label((0, R), "y", pos="below left")
    c.tick((1, 0), (0, 1))
    c.label((1, 0), "1", pos="below right", size="small")
    c.helper((r, 0), (r, r))
    c.tick((r, 0), (0, 1))
    c.label((r, 0), r"\tfrac{1}{\sqrt2}", pos="below left", size="small")
    c.point((r, r))
