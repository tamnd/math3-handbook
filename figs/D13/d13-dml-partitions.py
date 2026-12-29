"""D13, Chapter 4, fig:dml-partitions. The partition lattice Pi_4 by rank, with 1, 6, 7 and 1 elements. Checked: the
15 partitions of {1, 2, 3, 4}, the order by refinement, the lines are the covers, the ranks are 4 minus the number
of blocks, and 12|34 and 13|24 have the meet 0 and the join 1, so 2 + 2 > 3 + 0."""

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
assert len(PARTS) == 15


def refines(p, q):
    return all(any(b <= c for c in q) for b in p)


def rank(p):
    return 4 - len(p)


def covers(p, q):
    return refines(p, q) and rank(q) == rank(p) + 1


assert [sum(1 for p in PARTS if rank(p) == r) for r in range(4)] == [1, 6, 7, 1]
assert all(covers(p, q) == (p != q and refines(p, q) and
                            not any(r not in (p, q) and refines(p, r) and refines(r, q) for r in PARTS))
           for p in PARTS for q in PARTS)


def name(p):
    blocks = sorted((sorted(b) for b in p if len(b) > 1), key=lambda b: (-len(b), b))
    return "|".join("".join(map(str, b)) for b in blocks)


BY = {name(p): p for p in PARTS if 0 < rank(p) < 3}
ORDER = [["12", "13", "14", "23", "24", "34"], ["123", "12|34", "124", "13|24", "134", "14|23", "234"]]
assert sorted(sum(ORDER, [])) == sorted(BY)
X, Y = BY["12|34"], BY["13|24"]
lower = [p for p in PARTS if refines(p, X) and refines(p, Y)]
upper = [p for p in PARTS if refines(X, p) and refines(Y, p)]
assert lower == [p for p in PARTS if rank(p) == 0] and upper == [p for p in PARTS if rank(p) == 3]
assert rank(X) + rank(Y) == 4 > 3 == rank(upper[0]) + rank(lower[0])

AT = {}
for p in PARTS:
    if rank(p) == 0:
        AT[p] = (0.0, 0.0)
    elif rank(p) == 3:
        AT[p] = (0.0, 3.0)
    else:
        row = ORDER[rank(p) - 1]
        AT[p] = ((row.index(name(p)) - (len(row) - 1) / 2) * (1.05 if rank(p) == 1 else 0.85), float(rank(p)))
MARK = {X, Y, lower[0], upper[0]}
EDGES = [(p, q) for p in PARTS for q in PARTS if covers(p, q)]
assert len(EDGES) == 6 + 18 + 7

ALT = ("The 15 partitions of the set 1, 2, 3, 4 in four rows by rank. The bottom row holds the partition into single "
       "points. The second row holds the six partitions with one block of two points, 12, 13, 14, 23, 24 and 34. The "
       "third row holds seven partitions: the four with a block of three points and the three with two blocks of "
       "two points, 12|34, 13|24 and 14|23. The top row holds the partition with one block. Lines join each "
       "partition to those that it refines in one step. The bottom, the top, 12|34 and 13|24 are marked.")


@figure("d13-dml-partitions", size=(FULL, 2.6), aspect="equal", alt=ALT)
def draw(c):
    for p, q in EDGES:
        c.segment(AT[p], AT[q], width=0.4, color="muted")
    for p, xy in AT.items():
        lab = r"\hat{0}" if rank(p) == 0 else r"\hat{1}" if rank(p) == 3 else name(p)
        pos = "below" if rank(p) < 2 else "above"
        c.point(xy, label=lab, pos=pos, r=2.2 if p in MARK else 1.6, color="accent" if p in MARK else "ink",
                lcolor="ink", size="scriptsize", halo=True)
