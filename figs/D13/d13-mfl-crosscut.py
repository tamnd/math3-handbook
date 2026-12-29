"""D13, Chapter 6, fig:mfl-crosscut. The lattice of the closed sets of four points 1, 2, 3, 4, where 1, 2, 3 lie on a
line and 4 does not, and the sets of atoms with join the top.
Checked: the closed sets are the empty set, the four points, the lines 123, 14, 24, 34 and the whole set; they are
closed under intersection; the lines are the covers; mu(0, top) is -2 by the recursion; the sets of atoms with join
the top are 124, 134, 234 and 1234, so the signed count is -3 + 1 = -2."""

from itertools import combinations

from mhb.figlib import FULL, figure

E = frozenset({1, 2, 3, 4})
LINES = [frozenset(s) for s in ({1, 2, 3}, {1, 4}, {2, 4}, {3, 4})]
CLOSED = [frozenset()] + [frozenset({i}) for i in sorted(E)] + LINES + [E]
assert all(a & b in CLOSED for a in CLOSED for b in CLOSED)


def closure(s):
    return min((c for c in CLOSED if s <= c), key=len)


def covers(a, b):
    return a < b and not any(a < c < b for c in CLOSED)


MU = {}
for x in sorted(CLOSED, key=len):
    MU[x] = 1 if not x else -sum(MU[z] for z in CLOSED if z < x)
assert MU[E] == -2
SPAN = [s for k in range(5) for s in combinations(sorted(E), k) if closure(frozenset(s)) == E]
assert SPAN == [(1, 2, 4), (1, 3, 4), (2, 3, 4), (1, 2, 3, 4)]
assert sum((-1) ** len(s) for s in SPAN) == MU[E]

AT = {frozenset(): (0.0, 0.0), E: (0.0, 3.6)}
for i, p in enumerate(sorted(E)):
    AT[frozenset({p})] = (-1.65 + 1.1 * i, 1.2)
for i, ln in enumerate(LINES):
    AT[ln] = (-1.65 + 1.1 * i, 2.4)
EDGES = [(a, b) for a in CLOSED for b in CLOSED if covers(a, b)]
assert len(EDGES) == 4 + 9 + 4


def name(s):
    if not s:
        return r"\hat{0}"
    if s == E:
        return r"\hat{1}"
    return "".join(str(p) for p in sorted(s))


def pos(s):
    if not s:
        return "below"
    if s == E:
        return "above"
    side = "left" if AT[s][0] < 0 else "right"
    return ("below " if len(s) == 1 else "above ") + side


ALT = ("Left: a lattice with a bottom, four atoms 1, 2, 3, 4 in a row, four lines 123, 14, 24, 34 in the row above, and a "
       "top. Right: the four sets of atoms whose join is the top, namely 124, 134 and 234 with sign minus 1 and 1234 "
       "with sign plus 1; the sum is minus 2.")


@figure("d13-mfl-crosscut", size=(FULL * 0.85, 2.7), aspect="equal", alt=ALT)
def draw(c):
    for a, b in EDGES:
        c.segment(AT[a], AT[b], width=0.4, color="muted")
    for s, xy in AT.items():
        c.point(xy, label=name(s), pos=pos(s), r=1.8 if s == E else 1.5, color="accent" if s == E else "ink",
                lcolor="ink", size="scriptsize", halo=True)
    x0 = 2.9
    for i, s in enumerate(SPAN):
        y = 3.0 - 0.7 * i
        sign = "+1" if len(s) % 2 == 0 else "-1"
        c.label((x0, y), r"\{%s\}\quad {%s}" % (", ".join(map(str, s)), sign), pos="right", size="scriptsize")
    c.label((x0, 3.0 - 0.7 * 4), r"\text{sum}\quad {-2}", pos="right", size="scriptsize")
