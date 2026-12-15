"""F1, Chapter 9, fig:units-mod-10. The classes modulo 10 that have an inverse.

The ten classes stand round a circle. The four classes coprime to 10, namely 1, 3, 7 and 9, are in the accent, and a
chord joins 3 and 7, since 3 * 7 = 21 is 1 modulo 10. The classes 1 and 9 are their own inverses (9 * 9 = 81). The
other six share a factor 2 or 5 with 10, and have no inverse. The method: the program searches each class for an
inverse and checks that it finds one exactly when gcd(a, 10) = 1.
"""

import math

from mhb.figlib import figure

N = 10
INV = {a: b for a in range(N) for b in range(N) if a * b % N == 1}
assert INV == {1: 1, 3: 7, 7: 3, 9: 9}
assert set(INV) == {a for a in range(N) if math.gcd(a, N) == 1}

R = 1.0


def at(k, r=R):
    t = math.radians(90 - 36 * k)
    return (r * math.cos(t), r * math.sin(t))


ALT = ("Ten points round a circle, labelled 0 to 9. The points 1, 3, 7 and 9 are filled and in colour; the others "
       "are hollow and grey. A coloured chord joins 3 and 7. Small loops at 1 and at 9 mark that each is its own "
       "inverse.")


@figure("f1-units-mod-10", size=(2.4, 2.4), alt=ALT)
def units(c):
    c.circle((0, 0), R, color="light", width=0.6)
    c.path([at(3, 0.97), at(7, 0.97)], color="accent", width=1.0, arrow="<->")
    for k in (1, 9):
        x, y = at(k, R + 0.0)
        c.circle((x * 0.86, y * 0.86), 0.14, color="accent", width=0.7)
    for k in range(N):
        unit = k in INV
        c.point(at(k), color="accent" if unit else "muted", hollow=not unit, r=2.0)
        c.label(at(k, 1.2), str(k), pos="center", size="footnotesize", color="accent" if unit else "muted")
