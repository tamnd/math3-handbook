"""F1, Chapter 9, fig:necklaces. Strings of p beads in a colours, grouped by rotation, for Fermat's theorem.

(a) p = 3 and a = 2: the 8 strings fall into the 2 one-colour strings and 2 groups of 3 rotations. (b) p = 5 and
a = 2: the 30 strings with both colours fall into 6 groups of 5 rotations; one ring of each group is shown. Since p is
prime, each string with two colours has p different rotations, so p divides a^p - a. The method: the program forms
the rotation classes and checks their sizes.
"""

import math
from itertools import product

from mhb.figlib import FULL, figure


def classes(p, a):
    seen, out = set(), []
    for s in product(range(a), repeat=p):
        if s in seen:
            continue
        orbit = []
        for k in range(p):
            r = s[k:] + s[:k]
            if r not in orbit:
                orbit.append(r)
        seen.update(orbit)
        out.append(orbit)
    return out


C3 = classes(3, 2)
C5 = [o for o in classes(5, 2) if len(o) > 1]
assert [len(o) for o in C3] == [1, 3, 3, 1]
assert len(C5) == 6 and all(len(o) == 5 for o in C5) and 2 ** 5 - 2 == 30

ALT = ("Two panels of small rings of beads, each bead filled in colour or hollow. Left, rings of three beads in four "
       "rows: one all hollow, three rings with one coloured bead in its three places, three rings with two "
       "coloured beads, one all coloured. Right, six rings of five beads, one for each group of five rotations.")


def ring(c, x, y, s, r=0.3):
    p = len(s)
    c.circle((x, y), r, color="light", width=0.5)
    for i, b in enumerate(s):
        t = math.radians(90 - 360 * i / p)
        q = (x + r * math.cos(t), y + r * math.sin(t))
        c.point(q, color="accent" if b else "muted", hollow=not b, r=2.0)


@figure("f1-necklaces", size=(FULL, 2.2), panels=2, ratios=(1.2, 1), share=False, alt=ALT)
def necklaces(a, b):
    order = sorted(C3, key=lambda o: sum(o[0]))
    for i, orbit in enumerate(order):
        y = -0.85 * i
        for j, s in enumerate(orbit):
            ring(a, 0.9 * j, y, s)
        a.label((2.45, y), f"{len(orbit)}", pos="center", size="footnotesize", color="muted")
    a.caption = r"$p = 3$: $2^3 = 1 + 3 + 3 + 1$"
    for i, orbit in enumerate(C5):
        ring(b, 0.95 * (i % 3), -0.95 * (i // 3), orbit[0], r=0.33)
    b.caption = r"$p = 5$: $2^5 - 2 = 6 \cdot 5$"
