"""G12, Chapter 10, fig:ccls-opening.

The five subgroups of the center of SU(2) x SU(2), as sets of filled points, and the quotients by them.

The program finds all subgroups of {1, -1} x {1, -1} and checks that there are five, and that the swap of the factors
exchanges the second and the third one and keeps the others.
"""

import itertools

from mhb.figlib import FULL, figure

C = [(1, 1), (-1, 1), (1, -1), (-1, -1)]
SUBGROUPS = [set(s) for k in range(1, 5) for s in itertools.combinations(C, k)
             if (1, 1) in s and all((a[0] * b[0], a[1] * b[1]) in s for a in s for b in s)]
assert len(SUBGROUPS) == 5
LIST = [({(1, 1)}, r"SU(2) \times SU(2)"), ({(1, 1), (-1, 1)}, r"SO(3) \times SU(2)"),
        ({(1, 1), (1, -1)}, r"SU(2) \times SO(3)"), ({(1, 1), (-1, -1)}, "SO(4)"), (set(C), r"SO(3) \times SO(3)")]
assert all(s in SUBGROUPS for s, _ in LIST) and len({frozenset(s) for s, _ in LIST}) == 5
SWAP = [{(b, a) for a, b in s} for s, _ in LIST]
assert [SWAP.index(s) for s, _ in LIST] == [0, 2, 1, 3, 4]
ALT = ("Five squares of four points. In the first one point is filled, in the next three two points, in the last one all "
       "four. A curved arrow with two heads joins the second and the third square.")


@figure("g12-ccls-opening", size=(FULL, 1.75), alt=ALT)
def picture(c):
    W, h = 10.0, 1.9
    for k, (s, name) in enumerate(LIST):
        x = k * W
        c.path([(x - h, -h), (x + h, -h), (x + h, h), (x - h, h)], closed=True, color="light", width=0.6)
        for p in C:
            c.point((x + h * p[0], h * p[1]), hollow=p not in s, color="accent" if p in s else "ink", r=2.6)
            if k == 0:
                c.label((x + h * p[0], h * p[1]), f"({p[0]},{p[1]})", pos="above" if p[1] > 0 else "below", gap=5,
                        size="scriptsize")
        c.label((x, -5.6), name, pos="center", size="footnotesize")
    c.arc((1.5 * W, h), 0.36 * W, 28, 152, color="muted", width=0.8, arrow="<->")
