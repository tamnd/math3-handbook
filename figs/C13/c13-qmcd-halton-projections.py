"""C13, Chapter 5, fig:qmcd-halton-projections. The first 256 Halton points projected on two coordinates. Left: the
bases 2 and 3. Right: the bases 47 and 53, the 15th and 16th primes.
Checked: 47 and 53 are the 15th and 16th primes; for i < 47 the right panel has the points (i/47, i/53) on one line
through the origin; the right panel has fewer than 12 distinct values of x_2 - (47/53) x_1 among its first 47 points
(it has one), while the left panel has no such line."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure  # noqa: E402

import numpy as np  # noqa: E402


def primes(k):
    out, p = [], 2
    while len(out) < k:
        if all(p % q for q in out):
            out.append(p)
        p += 1
    return out


def radical_inverse(i, b):
    x, f = 0.0, 1.0 / b
    while i > 0:
        x += (i % b) * f
        i //= b
        f /= b
    return x


PS = primes(16)
assert PS[14] == 47 and PS[15] == 53
LOW = np.array([[radical_inverse(i, 2), radical_inverse(i, 3)] for i in range(256)])
HIGH = np.array([[radical_inverse(i, 47), radical_inverse(i, 53)] for i in range(256)])
for i in range(47):
    assert abs(HIGH[i, 0] - i / 47) < 1e-12 and abs(HIGH[i, 1] - i / 53) < 1e-12
assert len(np.unique(np.round(HIGH[:47, 1] - 47 / 53 * HIGH[:47, 0], 9))) == 1
assert len(np.unique(np.round(LOW[:47, 1] - 47 / 53 * LOW[:47, 0], 9))) > 40

ALT = ("Two unit squares with 256 dots each. Left, the bases 2 and 3: the dots are spread evenly. Right, the bases 47 "
       "and 53: the dots lie on a few parallel straight lines that rise from the lower left to the upper right, with "
       "wide empty bands between the lines.")


@figure("c13-qmcd-halton-projections", size=(4.4, 2.1), panels=2, alt=ALT)
def draw(a, b):
    for cv, pts, name in ((a, LOW, r"\text{bases } 2, 3"), (b, HIGH, r"\text{bases } 47, 53")):
        cv.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted")
        cv.scatter(pts, color="accent", r=1.0)
        cv.label((0.5, 1.0), name, pos="above", size="footnotesize")
