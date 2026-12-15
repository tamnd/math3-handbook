"""S12, Chapter 8, fig:irr-squares-proof. A square of side p = 17 with two squares of side q = 12 in opposite
corners. They overlap in a square of side 2q - p = 7 in the middle and leave two corner squares of side p - q = 5.

Method: the numbers 17 and 12 are the near solution of p^2 = 2 q^2 from the table (289 and 288). The code checks
the identity (2q - p)^2 - 2 (p - q)^2 = -(p^2 - 2 q^2) for all p, q up to 40, which is the step of the proof.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_irr import DARK, LIGHT, MID, square  # noqa: E402

from mhb.figlib import figure  # noqa: E402

P, Q = 17, 12
for p in range(41):
    for q in range(41):
        assert (2 * q - p) ** 2 - 2 * (p - q) ** 2 == -(p * p - 2 * q * q)
assert (2 * Q - P, P - Q) == (7, 5) and P * P - 2 * Q * Q == 1


@figure("s12-irr-squares-proof", size=(2.4, 2.4), alt="A big square of side p. Two shaded squares of side q sit in its lower left and upper right corners and overlap in a darker middle square of side 2q minus p. The upper left and lower right corners are two small white squares of side p minus q.")
def squares_proof(c):
    square(c, 0, 0, P, fill="white")
    square(c, 0, 0, Q, fill=LIGHT)
    square(c, P - Q, P - Q, Q, fill=MID)
    square(c, P - Q, P - Q, 2 * Q - P, fill=DARK)
    c.label((P / 2, P / 2), "2q - p", pos="center", halo=True, size="footnotesize")
    c.label((Q + (P - Q) / 2, (P - Q) / 2), "p - q", pos="center", size="footnotesize")
    c.label(((P - Q) / 2, Q + (P - Q) / 2), "p - q", pos="center", size="footnotesize")
    c.brace((P, -0.4), (0, -0.4), "p")
    c.brace((-0.4, 0), (-0.4, Q), "q")
    c.brace((P + 0.4, P), (P + 0.4, P - Q), "q")
