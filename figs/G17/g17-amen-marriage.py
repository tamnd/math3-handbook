"""G17, Chapter 7, fig:amen-marriage.

Four points with finite sets of neighbours. The program checks the condition |N(K)| >= 2|K| for all sets K of points
above, finds two partners for each point by augmenting paths, and shows them as thick lines.
"""

from itertools import combinations

from mhb.figlib import WIDE, figure

NEAR = {0: [0, 1, 2], 1: [1, 2, 3, 4], 2: [3, 4, 5, 6], 3: [5, 6, 7, 8]}
SIZES = {k: set().union(*(NEAR[i] for i in k)) for r in range(1, 5) for k in combinations(NEAR, r)}
assert all(len(n) >= 2 * len(k) for k, n in SIZES.items())
assert len(SIZES[0, 1, 2]) == 7

PARTNER = {}


def find(x, seen):
    for y in NEAR[x[0]]:
        if y not in seen:
            seen.add(y)
            if y not in PARTNER or find(PARTNER[y], seen):
                PARTNER[y] = x
                return True
    return False


assert all(find((x, i), set()) for x in NEAR for i in (0, 1))
PAIRS = {(x[0], y) for y, x in PARTNER.items()}
assert len(PAIRS) == 8
ALT = ("Four points above and nine points below. Lines join each upper point to three or four lower points. Two lines at "
       "each upper point are thick, and the eight lower ends of the thick lines are different.")


@figure("g17-amen-marriage", size=(WIDE, 1.75), aspect="free", alt=ALT)
def marriage(c):
    c.view(-0.9, 8.4, -0.45, 1.4)
    top = {x: (sum(ys) / len(ys), 1.0) for x, ys in NEAR.items()}
    for thick in (False, True):
        for x, ys in NEAR.items():
            for y in ys:
                if ((x, y) in PAIRS) == thick:
                    c.path([top[x], (y, 0)], color="accent" if thick else "muted", width=1.8 if thick else 0.6)
    for x, p in top.items():
        c.point(p, color="ink", r=2.3)
        c.label(p, f"x_{x + 1}", pos="above")
    for y in range(9):
        c.point((y, 0), color="accent" if any(b == y for _, b in PAIRS) else "muted", r=2.1)
    c.label((-0.55, 1), "X", pos="center")
    c.label((-0.55, 0), "Y", pos="center")
