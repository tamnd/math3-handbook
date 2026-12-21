"""A8, Chapter 8, fig:symr-dominance. The Hasse diagram of the dominance order on the partitions of 6.

The program lists the 11 partitions of 6, compares their partial sums, and finds the covering pairs: mu covers lambda
when mu strictly dominates lambda with nothing between them. It checks that the only pairs that are not comparable are
(4, 1, 1), (3, 3) and (3, 1, 1, 1), (2, 2, 2), that the diagram has 12 edges, and that conjugation maps the covering
pairs onto themselves with the order reversed. The levels of the drawing come from the longest chain below each node.
"""

from mhb.figlib import FULL, figure

N = 6


def partitions(n, m=None):
    m = n if m is None else m
    if n == 0:
        return [()]
    return [(k,) + r for k in range(min(n, m), 0, -1) for r in partitions(n - k, k)]


def conjugate(lam):
    return tuple(sum(1 for x in lam if x > j) for j in range(lam[0])) if lam else ()


def dominates(a, b):
    sa = sb = 0
    for i in range(N):
        sa += a[i] if i < len(a) else 0
        sb += b[i] if i < len(b) else 0
        if sa < sb:
            return False
    return True


PARTS = partitions(N)
assert len(PARTS) == 11
INCOMP = [(a, b) for i, a in enumerate(PARTS) for b in PARTS[i + 1:] if not dominates(a, b) and not dominates(b, a)]
assert INCOMP == [((4, 1, 1), (3, 3)), ((3, 1, 1, 1), (2, 2, 2))]
STRICT = {(a, b) for a in PARTS for b in PARTS if a != b and dominates(a, b)}
COVERS = [(a, b) for (a, b) in STRICT if not any((a, m) in STRICT and (m, b) in STRICT for m in PARTS)]
assert len(COVERS) == 12
assert {(conjugate(b), conjugate(a)) for (a, b) in COVERS} == set(COVERS)
LEVEL = {}
for lam in reversed(PARTS):
    LEVEL[lam] = max([LEVEL[b] + 1 for (a, b) in COVERS if a == lam], default=0)
assert LEVEL[(6,)] == 8 and LEVEL[(1,) * 6] == 0
assert LEVEL[(4, 1, 1)] == LEVEL[(3, 3)] and LEVEL[(3, 1, 1, 1)] == LEVEL[(2, 2, 2)]


def name(lam):
    out, i = [], 0
    while i < len(lam):
        j = i
        while j < len(lam) and lam[j] == lam[i]:
            j += 1
        out.append(f"{lam[i]}^{j - i}" if j - i >= 3 else ", ".join([str(lam[i])] * (j - i)))
        i = j
    return "(" + ", ".join(out) + ")"


POS = {}
for lev in range(9):
    row = [lam for lam in PARTS if LEVEL[lam] == lev]
    for k, lam in enumerate(row):
        POS[lam] = ((8 - lev) * 1.55, -(k - (len(row) - 1) / 2) * 1.5)

ALT = ("A chain of partitions of 6 joined by edges, from (6) on the left through (5, 1), (4, 2), then the pair "
       "(4, 1, 1) above (3, 3), then (3, 2, 1), then the pair (3, 1^3) above (2^3), then (2, 2, 1, 1), (2, 1^4) and "
       "(1^6) on the right. Each node of a pair is joined to the node before it and to the node after it.")


@figure("a8-symr-dominance", size=(FULL, 1.6), alt=ALT)
def hasse(c):
    for a, b in COVERS:
        c.segment(POS[a], POS[b], color="muted", width=0.6)
    for lam in PARTS:
        c.label(POS[lam], name(lam), pos="center", size="footnotesize", halo=True)
