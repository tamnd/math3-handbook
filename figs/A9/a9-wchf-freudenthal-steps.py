"""A9, Chapter 12, fig:wchf-freudenthal-steps. The multiplicities of L(2, 2) of sl_3 by Freudenthal's formula.

The program runs the formula on the dominant weights from the top down and checks the multiplicities 1, 1, 1, 2, 3 and the
dimension 27. The four panels follow the order of the computation.
"""

import math
from itertools import permutations

from mhb.figlib import FULL, figure, tint

EPS = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in (30, 150, 270)]
S = 0.31
RHO = (1, 0, -1)
POS = ((1, -1, 0), (0, 1, -1), (1, 0, -1))


def add(u, v, k=1):
    return tuple(x + k * y for x, y in zip(u, v))


def dot(u, v):
    return sum(x * y for x, y in zip(u, v))


ORDER = [(2, 0, -2), (2, -1, -1), (1, 1, -2), (1, 0, -1), (0, 0, 0)]      # (2,2), (3,0), (0,3), (1,1), (0,0)
MULT, USED = {}, {}
for mu in ORDER:
    total, used = 0, []
    for a in POS:
        nu = add(mu, a)
        while nu in MULT:
            total += 2 * dot(nu, a) * MULT[nu]
            used.append(nu)
            nu = add(nu, a)
    top = add(ORDER[0], RHO)
    factor = dot(top, top) - dot(add(mu, RHO), add(mu, RHO))
    m = 1 if mu == ORDER[0] else total // factor
    assert mu == ORDER[0] or (factor > 0 and m * factor == total)
    USED[mu] = used
    for p in set(permutations(mu)):
        MULT[p] = m
assert [MULT[mu] for mu in ORDER] == [1, 1, 1, 2, 3] and len(MULT) == 19 and sum(MULT.values()) == 27
assert [len(USED[mu]) for mu in ORDER] == [0, 1, 1, 3, 6]
PANELS = [(ORDER[:1], None, "(2, 2)"), (ORDER[1:3], ORDER[1], "(3, 0), (0, 3)"), (ORDER[3:4], ORDER[3], "(1, 1)"), (ORDER[4:], ORDER[4], "(0, 0)")]
ALT = ("Four panels with the weights of L(2, 2) on a hexagonal grid. The first has the six corners with multiplicity 1. The "
       "second adds six weights with multiplicity 1 on the sides. The third adds an inner hexagon with multiplicity 2. The "
       "last adds the center with multiplicity 3. Colored lines run from one new dominant weight to the higher weights that "
       "enter its sum: one, three and six weights in the last three panels. "
       "Below each panel stand its new dominant weights.")


def at(w, ox):
    x, y = (S * sum(k * e[i] for k, e in zip(w, EPS)) for i in (0, 1))
    return ox + x, y


@figure("a9-wchf-freudenthal-steps", size=(FULL, 2.2), alt=ALT)
def steps(c):
    done = []
    for k, (new, focus, name) in enumerate(PANELS):
        ox = 2.6 * k
        now = [w for mu in new for w in set(permutations(mu))]
        ring = sorted(set(permutations(ORDER[0])), key=lambda w: math.atan2(at(w, 0)[1], at(w, 0)[0]))
        c.polygon([at(w, ox) for w in ring], fill=tint("accent", 0.93), color="muted", width=0.4)
        if focus:
            for nu in USED[focus]:
                c.segment(at(focus, ox), at(nu, ox), color="accent", width=1.0)
        for w in done:
            c.circle(at(w, ox), 0.15, fill="white", color="muted", width=0.5)
        for w in now:
            c.circle(at(w, ox), 0.15, fill="white", color="accent", width=1.5)
        for w in done + now:
            c.label(at(w, ox), str(MULT[w]), pos="center", size="footnotesize")
        done += now
        c.label((ox, -1.4), name, pos="center", size="footnotesize", color="muted")
