"""A8, Chapter 3, fig:chor-eigenvalues. The eigenvalues of the standard representation of S_4 on unit circles.

A permutation with cycles of lengths l_1, l_2, ... acts on C^4 with eigenvalues the l_j-th roots of unity, one set
for each cycle. The standard representation is the permutation representation minus one copy of the trivial one, so
its eigenvalues are these roots with one 1 removed. The program checks that the eigenvalue sums are the character
values 3, 1, -1, 0, -1, that they equal (fixed points) - 1, and that all eigenvalues lie on the unit circle.
"""

import cmath
import math

from mhb.figlib import FULL, figure

CLASSES = [("1", (1, 1, 1, 1), 4), (r"(1\ 2)", (2, 1, 1), 2), (r"(1\ 2)(3\ 4)", (2, 2), 0),
           (r"(1\ 2\ 3)", (3, 1), 1), (r"(1\ 2\ 3\ 4)", (4,), 0)]


def eigen(cycles):
    out = []
    for n in cycles:
        out += [k / n for k in range(n)]  # an eigenvalue as a fraction of a turn
    out.remove(0)
    return sorted(out)


EIG = [eigen(cyc) for _, cyc, _ in CLASSES]
SUMS = [round(sum(cmath.exp(2j * math.pi * t) for t in e).real, 12) for e in EIG]
assert SUMS == [3, 1, -1, 0, -1]
assert SUMS == [fix - 1 for _, _, fix in CLASSES]
assert all(abs(sum(cmath.exp(2j * math.pi * t) for t in e).imag) < 1e-12 for e in EIG)
assert all(len(e) == 3 for e in EIG)

ALT = ("Five unit circles in a row, one for each class of S 4. On each circle the three eigenvalues of an element "
       "of the class are dots, with an extra ring for each repeat: 1 three times; 1 twice and minus 1; 1 and minus 1 "
       "twice; 1 and the two primitive cube roots of 1; i, minus 1 and minus i. Below each circle stands the sum, "
       "3, 1, minus 1, 0, minus 1.")


@figure("a8-chor-eigenvalues", size=(FULL, 1.75), alt=ALT)
def eigenvalues(c):
    for k, (name, _, _) in enumerate(CLASSES):
        x0 = 2.8 * k
        c.segment((x0 - 1.2, 0), (x0 + 1.2, 0), color="light", width=0.4)
        c.segment((x0, -1.2), (x0, 1.2), color="light", width=0.4)
        c.circle((x0, 0), 1.0, color="muted", width=0.5)
        for t in sorted(set(EIG[k])):
            p = (x0 + math.cos(2 * math.pi * t), math.sin(2 * math.pi * t))
            c.point(p, color="accent", r=2.0)
            for m in range(1, EIG[k].count(t)):
                c.circle(p, 0.11 + 0.09 * m, color="accent", width=0.5)
        c.label((x0, 1.55), name, pos="center", size="scriptsize")
        c.label((x0, -1.6), rf"\chi = {int(SUMS[k])}", pos="center", size="footnotesize")
