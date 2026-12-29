"""A14, Chapter 1, fig:ltc-partitions. The fifteen partitions of {1, 2, 3, 4} ordered by refinement. Checked: the
partitions are generated, there are 15, the rows by the number of blocks have 1, 6, 7 and 1 partitions (from the
bottom), the lines are the covers of refinement (one merge of two blocks), and the join of 12|34 and 13|24 is the
partition with one block, found as the finest partition that both refine."""

from mhb.figlib import FULL, figure


def partitions(xs):
    if not xs:
        yield []
        return
    first, rest = xs[0], xs[1:]
    for p in partitions(rest):
        yield [[first]] + p
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]


def canon(p):
    return frozenset(frozenset(b) for b in p)


PARTS = [canon(p) for p in partitions([1, 2, 3, 4])]
assert len(PARTS) == len(set(PARTS)) == 15


def name(p):
    return "|".join("".join(str(x) for x in sorted(b)) for b in sorted(p, key=min))


def finer(p, q):
    """p refines q: each block of p lies in a block of q."""
    return all(any(b <= c for c in q) for b in p)


ROWS = {k: [p for p in PARTS if len(p) == k] for k in (4, 3, 2, 1)}
assert [len(ROWS[k]) for k in (4, 3, 2, 1)] == [1, 6, 7, 1]
COVERS = [(p, q) for p in PARTS for q in PARTS if p != q and finer(p, q) and len(p) == len(q) + 1]
assert len(COVERS) == 6 + 18 + 7

# The order of the names in each row, chosen to keep the lines short.
ORDER = {4: ["1|2|3|4"],
         3: ["12|3|4", "13|2|4", "1|23|4", "14|2|3", "1|24|3", "1|2|34"],
         2: ["123|4", "12|34", "124|3", "13|24", "134|2", "14|23", "1|234"],
         1: ["1234"]}
BY = {name(p): p for p in PARTS}
assert all(sorted(ORDER[k]) == sorted(name(p) for p in ROWS[k]) for k in ORDER)

A, B = BY["12|34"], BY["13|24"]
JOIN = min((q for q in PARTS if finer(A, q) and finer(B, q)), key=lambda q: -len(q))
assert all(finer(JOIN, q) for q in PARTS if finer(A, q) and finer(B, q))
assert name(JOIN) == "1234"
MARKED = {A, B, JOIN}

DX = {4: 1.0, 3: 1.0, 2: 0.9, 1: 1.0}
AT = {}
for k, names in ORDER.items():
    for i, s in enumerate(names):
        AT[BY[s]] = ((i - (len(names) - 1) / 2) * DX[k], 4 - k)

ALT = ("The fifteen partitions of 1, 2, 3, 4 in four rows, written by their blocks with bars between them. The bottom "
       "row has 1|2|3|4. The second row has the six partitions with one block of two elements. The third row has "
       "the seven partitions with two blocks: four with a block of three elements and three with two blocks of two. "
       "The top row has 1234. Lines join each partition to the partitions above it that merge two of its blocks. "
       "The partitions 12|34 and 13|24 and the top 1234 are in color.")


@figure("a14-ltc-partitions", size=(0.95 * FULL, 2.3), aspect="auto", alt=ALT)
def partition_lattice(c):
    for p, q in COVERS:
        c.segment(AT[p], AT[q], color="muted" if not (p in MARKED and q in MARKED) else "accent", width=0.5)
    for p, at in AT.items():
        c.label(at, name(p), pos="center", size="scriptsize", halo=True, color="accent" if p in MARKED else "ink")
