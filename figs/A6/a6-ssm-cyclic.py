"""A6, Chapter 10, fig:ssm-cyclic. The six roots of x^6 - 1 on the unit circle, grouped by their order.

The root exp(2 pi i k/6) has order 6/gcd(k, 6), and the roots of order d are the roots of Phi_d. Chords join the two
roots of Phi_3 and the two roots of Phi_6. The program checks that the orders are 1, 6, 3, 2, 3, 6 for k = 0..5.
"""

import math

from mhb.figlib import FULL, figure

ORDER = [6 // math.gcd(k, 6) for k in range(6)]
assert ORDER == [1, 6, 3, 2, 3, 6]
NAME = {0: "1", 1: r"-\omega^2", 2: r"\omega", 3: "-1", 4: r"\omega^2", 5: r"-\omega"}
COLOR = {1: "ink", 2: "ink", 3: "accent", 6: "accent"}

ALT = ("The unit circle with six dots at the sixth roots of 1. The dot 1 is labelled Phi 1 and the dot minus 1 is "
       "labelled Phi 2. A vertical chord in the accent colour joins omega and omega squared, the roots of Phi 3, and "
       "another joins minus omega and minus omega squared, the roots of Phi 6.")


def root(k, r=1.0):
    a = 2 * math.pi * k / 6
    return (r * math.cos(a), r * math.sin(a))


@figure("a6-ssm-cyclic", size=(FULL, 2.2), alt=ALT)
def cyclic(c):
    c.circle((0, 0), 1.0, color="muted", width=0.5)
    for a, b, d in ((2, 4, 3), (1, 5, 6)):
        c.path([root(a), root(b)], color="accent", width=0.9)
        c.label((root(a)[0], 0), rf"\Phi_{d}", pos="left" if d == 3 else "right", size="footnotesize",
                color="accent", gap=4)
    for k in range(6):
        d = ORDER[k]
        c.point(root(k), r=1.8, color=COLOR[d])
        c.label(root(k, 1.0), NAME[k], pos={0: "above right", 3: "above left"}.get(k, math.degrees(2 * math.pi * k / 6)), size="footnotesize", color=COLOR[d])
    c.label((1.0, 0), r"\Phi_1", pos="below right", size="footnotesize")
    c.label((-1.0, 0), r"\Phi_2", pos="below left", size="footnotesize")
