"""N16, Chapter 12, fig:flr-vitali. Vitali's choice for 30 squares, and the triples of the chosen ones.

The rule, fixed before the run: SplitMix64 with the seed 12, the number of the chapter. For each square three numbers z
give the corner z mod 17, the corner z mod 9 and the side 2 + z mod 4. The choice goes from the largest side down, and
among equal sides the first one in the list wins. The program asserts that the chosen squares are disjoint, that each
square meets a chosen one that is at least as large, and that the triple of this one contains it.
"""

from mhb.figlib import FULL, figure, tint

MASK = (1 << 64) - 1


def splitmix(seed):
    s = seed
    while True:
        s = (s + 0x9E3779B97F4A7C15) & MASK
        z = s
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK
        yield z ^ (z >> 31)


g = splitmix(12)
SQUARES = [(next(g) % 17, next(g) % 9, 2 + next(g) % 4) for _ in range(30)]


def meet(p, q):
    """The squares of points [x, x + n) x [y, y + n) have a common point."""
    return p[0] < q[0] + q[2] and q[0] < p[0] + p[2] and p[1] < q[1] + q[2] and q[1] < p[1] + p[2]


CHOSEN = []
for q in sorted(SQUARES, key=lambda q: -q[2]):
    if not any(meet(q, c) for c in CHOSEN):
        CHOSEN.append(q)
for i, c in enumerate(CHOSEN):
    assert not any(meet(c, d) for d in CHOSEN[i + 1:])
for x, y, n in SQUARES:
    assert any(m >= n and meet((x, y, n), (u, v, m)) and u - m <= x and x + n <= u + 2 * m and v - m <= y
               and y + n <= v + 2 * m for u, v, m in CHOSEN)

ALT = ("Left, 30 squares of different sizes that overlap in part. Some of them are dark, and no two dark ones "
       "overlap. Right, the same squares, with a large light square around each dark one that has three times its "
       "side. The large squares cover all of the 30 squares.")


def corners(x, y, n):
    return [(x, y), (x + n, y), (x + n, y + n), (x, y + n)]


@figure("n16-flr-vitali", size=(FULL * 0.95, 2.2), panels=2, alt=ALT)
def vitali(left, right):
    for u, v, m in CHOSEN:
        right.path(corners(u - m, v - m, 3 * m), color="accent", closed=True, width=0.5, dash="dashed",
                   fill=tint("accent", 0.88), layer=0)
    for s in (left, right):
        for q in SQUARES:
            if q not in CHOSEN:
                s.path(corners(*q), color="muted", closed=True, width=0.5, fill="white", opacity=0.75, layer=1)
        for q in CHOSEN:
            s.path(corners(*q), color="accent", closed=True, width=0.5, fill=tint("accent", 0.35), layer=1)
        for q in SQUARES:
            if q not in CHOSEN:
                s.path(corners(*q), color="muted", closed=True, width=0.5)
        for q in CHOSEN:
            s.path(corners(*q), color="accent", closed=True, width=1.3)
