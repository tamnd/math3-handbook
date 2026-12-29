"""D13, Chapter 6, fig:mfl-partitions. The partition lattice Pi_4 by rank, with the atom a = 12 hollow and the five
partitions x with x v a = 1 marked. Checked: the 15 partitions of {1, 2, 3, 4}, the order by refinement, the lines
are the covers, the join is computed by merging blocks, exactly five partitions join with 12 to the top, and their
values of mu(0, x), found by the recursion, are -6, 2, 2, 1, 1 with the sum 0."""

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


def join(p, q):
    blocks = [set(b) for b in p] + [set(b) for b in q]
    merged = True
    while merged:
        merged = False
        for i in range(len(blocks)):
            for j in range(i + 1, len(blocks)):
                if blocks[i] & blocks[j]:
                    blocks[i] |= blocks.pop(j)
                    merged = True
                    break
            if merged:
                break
    return frozenset(frozenset(b) for b in blocks)


def covers(p, q):
    return refines(p, q) and rank(q) == rank(p) + 1


assert all(covers(p, q) == (p != q and refines(p, q) and
                            not any(r not in (p, q) and refines(p, r) and refines(r, q) for r in PARTS))
           for p in PARTS for q in PARTS)
BOT = next(p for p in PARTS if rank(p) == 0)
TOP = next(p for p in PARTS if rank(p) == 3)
assert all(refines(p, join(p, q)) and refines(q, join(p, q)) for p in PARTS for q in PARTS)
assert all(all(refines(join(p, q), r) for r in PARTS if refines(p, r) and refines(q, r)) for p in PARTS for q in PARTS)

MU = {}
for p in sorted(PARTS, key=rank):
    MU[p] = 1 if p == BOT else -sum(MU[q] for q in PARTS if q != p and refines(q, p))


def name(p):
    blocks = sorted((sorted(b) for b in p if len(b) > 1), key=lambda b: (-len(b), b))
    return "|".join("".join(map(str, b)) for b in blocks)


BY = {name(p): p for p in PARTS if 0 < rank(p) < 3}
A = BY["12"]
HIT = [p for p in PARTS if join(p, A) == TOP]
assert sorted(name(p) for p in HIT if p != TOP) == sorted(["134", "234", "13|24", "14|23"])
assert sorted(MU[p] for p in HIT) == [-6, 1, 1, 2, 2] and sum(MU[p] for p in HIT) == 0

ORDER = [["12", "13", "14", "23", "24", "34"], ["123", "12|34", "124", "13|24", "134", "14|23", "234"]]
assert sorted(sum(ORDER, [])) == sorted(BY)
AT = {}
for p in PARTS:
    if p == BOT:
        AT[p] = (0.0, 0.0)
    elif p == TOP:
        AT[p] = (0.0, 3.7)
    else:
        row = ORDER[rank(p) - 1]
        AT[p] = ((row.index(name(p)) - (len(row) - 1) / 2) * (1.05 if rank(p) == 1 else 0.85), float(rank(p)))
EDGES = [(p, q) for p in PARTS for q in PARTS if covers(p, q)]
assert len(EDGES) == 6 + 18 + 7

ALT = ("The 15 partitions of the set 1, 2, 3, 4 in four rows by rank, joined by lines where one partition refines "
       "the other in one step. The bottom row holds the partition into single points, the second row the six "
       "partitions with one pair, the third row the four partitions with a block of three and the three with two "
       "pairs, and the top row the partition with one block. The pair 12 is a hollow dot. Five dots are large: the "
       "top and the partitions 134, 234, 13|24 and 14|23.")


@figure("d13-mfl-partitions", size=(FULL, 3.0), aspect="equal", alt=ALT)
def draw(c):
    for p, q in EDGES:
        c.segment(AT[p], AT[q], width=0.4, color="muted")
    for p, xy in AT.items():
        lab = r"\hat{0}" if p == BOT else r"\hat{1}" if p == TOP else name(p)
        side = "left" if xy[0] <= 0 else "right"
        pos = "below" if p == BOT else "above" if p == TOP else ("below " if rank(p) == 1 else "above ") + side
        if p == A:
            c.point(xy, label="a = 12", pos=pos, r=2.4, color="accent", hollow=True, lcolor="ink",
                    size="scriptsize", halo=True)
        elif p in HIT:
            c.point(xy, label=lab, pos=pos, r=2.4, color="accent", lcolor="ink", size="scriptsize", halo=True)
        else:
            c.point(xy, label=lab, pos=pos, r=1.5, color="ink", lcolor="ink", size="scriptsize", halo=True)
