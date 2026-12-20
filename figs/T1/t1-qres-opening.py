"""T1, Chapter 3, fig:qres-opening. The squares modulo 13 as arrows x -> x^2.

The twelve units 1, ..., 12 modulo 13 sit twice: on an outer circle as the numbers x, and on an inner circle as the
possible squares. An arrow goes from x on the outer circle to x^2 mod 13 on the inner circle. The six residues 1, 3,
4, 9, 10, 12 on the inner circle receive two arrows each, from x and from 13 - x, and the six nonresidues receive
none. The program computes the squares and checks this.
"""

import math

from mhb.figlib import figure

P = 13
SQ = {x: x * x % P for x in range(1, P)}
RES = sorted(set(SQ.values()))
assert RES == [1, 3, 4, 9, 10, 12]
assert all(sum(1 for x in SQ if SQ[x] == r) == 2 for r in RES)


# Inner labels 3 and 9 sit on the chord between outer 3 and inner 9, so they move a little along the circle.
NUDGE = {3: (-0.4, 0.43), 9: (0.4, 0.36)}


def at(a, r):
    t = math.radians(90 - 360 * (a - 1) / (P - 1))
    return (r * math.cos(t), r * math.sin(t))


ALT = ("Two circles. The outer circle has the numbers 1 to 12, the inner circle has the numbers 1 to 12 again. An "
       "arrow goes from each outer number x to the inner number x squared modulo 13. The inner numbers 1, 3, 4, 9, 10 "
       "and 12 are filled and receive two arrows each; the other six are hollow and receive none.")


@figure("t1-qres-opening", size=(2.8, 2.8), alt=ALT)
def clock(c):
    R, r = 1.0, 0.55
    c.circle((0, 0), R, color="light", width=0.5)
    c.circle((0, 0), r, color="light", width=0.5)
    for x, s in SQ.items():
        p, q = at(x, R - 0.06), at(s, r + 0.06)
        c.arrow(p, q, color="series1", width=0.5)
    for a in range(1, P):
        c.point(at(a, R), color="ink", r=1.6)
        c.label(at(a, R + 0.16), str(a), pos="center", size="footnotesize")
        if a in RES:
            c.point(at(a, r), color="series2", r=1.8)
        else:
            c.point(at(a, r), color="muted", hollow=True, r=1.6)
        da, rl = NUDGE.get(a, (0, r - 0.14))
        c.label(at(a + da, rl), str(a), pos="center", size="scriptsize", color="series2" if a in RES else "muted",
                halo=True)
