"""D13, Chapter 6, fig:mfl-signs. The values mu(0, x) on the partition lattice Pi_4 and on the divisor lattice D_12.
Checked: the 15 partitions of {1, 2, 3, 4} ordered by refinement and the 6 divisors of 12 ordered by divisibility;
the lines are the covers; the values come from the recursion; in Pi_4 they are 1, -1 (six times), 2 (four times),
1 (three times) and -6; in D_12 they are 1, -1, -1, 0, 1, 0 at 1, 2, 3, 4, 6, 12; and in both lattices
(-1)^rank(x) mu(0, x) >= 0, with 0 exactly at 4 and 12, the elements that are not joins of atoms."""

from mhb.figlib import FULL, figure

PTS = (1, 2, 3, 4)


def partitions(s):
    if not s:
        yield []
        return
    first, rest = s[0], s[1:]
    for p in partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [p[i] | {first}] + p[i + 1:]
        yield p + [{first}]


PARTS = [frozenset(frozenset(b) for b in p) for p in partitions(PTS)]


def refines(p, q):
    return all(any(b <= c for c in q) for b in p)


def prank(p):
    return 4 - len(p)


MU = {}
for p in sorted(PARTS, key=prank):
    MU[p] = 1 if prank(p) == 0 else -sum(MU[q] for q in PARTS if q != p and refines(q, p))
assert sorted(MU.values()) == sorted([1] + [-1] * 6 + [2] * 4 + [1] * 3 + [-6])
assert all((-1) ** prank(p) * MU[p] > 0 for p in PARTS)


def name(p):
    blocks = sorted((sorted(b) for b in p if len(b) > 1), key=lambda b: (-len(b), b))
    return "|".join("".join(map(str, b)) for b in blocks)


ORDER = [["12", "13", "14", "23", "24", "34"], ["123", "12|34", "124", "13|24", "134", "14|23", "234"]]
AT = {}
for p in PARTS:
    if prank(p) == 0:
        AT[p] = (0.0, 0.0)
    elif prank(p) == 3:
        AT[p] = (0.0, 3.7)
    else:
        row = ORDER[prank(p) - 1]
        AT[p] = ((row.index(name(p)) - (len(row) - 1) / 2) * (1.05 if prank(p) == 1 else 0.85), float(prank(p)))
PEDGES = [(p, q) for p in PARTS for q in PARTS if refines(p, q) and prank(q) == prank(p) + 1]
assert len(PEDGES) == 31

DIV = [1, 2, 3, 4, 6, 12]


def dcovers(x, y):
    return y % x == 0 and y != x and not any(z not in (x, y) and z % x == 0 and y % z == 0 for z in DIV)


DMU = {}
for x in DIV:
    DMU[x] = 1 if x == 1 else -sum(DMU[z] for z in DIV if z != x and x % z == 0)
assert [DMU[x] for x in DIV] == [1, -1, -1, 0, 1, 0]
DRANK = {1: 0, 2: 1, 3: 1, 4: 2, 6: 2, 12: 3}
assert all(DRANK[y] == DRANK[x] + 1 for x in DIV for y in DIV if dcovers(x, y))
assert all((-1) ** DRANK[x] * DMU[x] >= 0 for x in DIV)
JOINS_OF_ATOMS = {1, 2, 3, 6}
assert {x for x in DIV if DMU[x] != 0} == JOINS_OF_ATOMS
X0 = 4.4
DAT = {1: (X0, 0.0), 2: (X0 - 0.75, 1.2), 3: (X0 + 0.75, 1.2), 4: (X0 - 1.5, 2.4), 6: (X0, 2.4), 12: (X0 - 0.75, 3.6)}
DEDGES = [(x, y) for x in DIV for y in DIV if dcovers(x, y)]
assert len(DEDGES) == 7
DPOS = {1: "below", 2: "below left", 3: "below right", 4: "left", 6: "right", 12: "above"}

ALT = ("Left: the partition lattice of four points in four rows, labelled with the values of the Moebius function from "
       "the bottom: 1 at the bottom, minus 1 at the six partitions of the second row, 2 at the four partitions with a "
       "block of three and 1 at the three partitions with two pairs in the third row, and minus 6 at the top. Right: "
       "the divisors of 12 as a grid with the values 1 at 1, minus 1 at 2 and at 3, 0 at 4, 1 at 6 and 0 at 12.")


def lab(v):
    return str(v)


@figure("d13-mfl-signs", size=(FULL, 2.6), aspect="equal", alt=ALT)
def draw(c):
    for p, q in PEDGES:
        c.segment(AT[p], AT[q], width=0.4, color="muted")
    for p, xy in AT.items():
        side = "left" if xy[0] <= 0 else "right"
        pos = "below" if prank(p) == 0 else "above" if prank(p) == 3 else ("below " if prank(p) == 1 else "above ") + side
        c.point(xy, label=lab(MU[p]), pos=pos, r=1.5, color="ink", lcolor="ink", size="scriptsize", halo=True)
    for x, y in DEDGES:
        c.segment(DAT[x], DAT[y], width=0.4, color="muted")
    for x, xy in DAT.items():
        c.point(xy, label=r"%d{:}\,{%d}" % (x, DMU[x]), pos=DPOS[x], r=1.8 if DMU[x] else 1.5,
                color="ink" if DMU[x] else "accent", hollow=DMU[x] == 0, lcolor="ink", size="scriptsize", halo=True)
