"""A15, Chapter 6, fig:frbg-complement. The conjugacy classes of subgroups of SL_2(5) and their orders."""

from itertools import product

from mhb.figlib import FULL, figure, tint

G = [m for m in product(range(5), repeat=4) if (m[0] * m[3] - m[1] * m[2]) % 5 == 1]
ONE = (1, 0, 0, 1)
assert len(G) == 120


def mul(a, b):
    return ((a[0] * b[0] + a[1] * b[2]) % 5, (a[0] * b[1] + a[1] * b[3]) % 5, (a[2] * b[0] + a[3] * b[2]) % 5, (a[2] * b[1] + a[3] * b[3]) % 5)


def close(gens):
    s, new = {ONE}, {ONE}
    while new:
        new = {mul(x, g) for x in new for g in gens} - s
        s |= new
    return frozenset(s)


def conj(s, g):
    h = (g[3], -g[1] % 5, -g[2] % 5, g[0])
    return frozenset(mul(mul(g, x), h) for x in s)


# every subgroup of SL_2(5) has two generators
SUBS = {close([a]) for a in G}
CYCLIC = set(SUBS)
SUBS |= {close([next(iter(sorted(x for x in s if close([x]) == s))), b]) for s in CYCLIC for b in G}
CLASSES = {}
for s in SUBS:
    CLASSES.setdefault(min(sorted(conj(s, g)) for g in G) and frozenset(min(tuple(sorted(conj(s, g))) for g in G)), set()).add(s)
ORDER = {len(k): v for k, v in CLASSES.items()}
assert len(CLASSES) == 12 and sorted(ORDER) == [1, 2, 3, 4, 5, 6, 8, 10, 12, 20, 24, 120]
LESS = {(a, b) for a in ORDER for b in ORDER if a < b and any(s < t for s in ORDER[a] for t in ORDER[b])}
COVER = {(a, b) for a, b in LESS if not any(a < m < b and any(s < u < t for s in ORDER[a] for u in ORDER[m] for t in ORDER[b]) for m in ORDER)
         or not any((a, m) in LESS and (m, b) in LESS for m in ORDER)}
assert COVER == {(1, 2), (1, 3), (1, 5), (2, 4), (2, 6), (2, 10), (3, 6), (4, 8), (4, 12), (4, 20), (5, 10), (6, 12), (6, 24), (8, 24),
                 (10, 20), (12, 120), (20, 120), (24, 120)}
ROUND = {n for n in ORDER if next(iter(ORDER[n])) in CYCLIC}
assert ROUND == {1, 2, 3, 4, 5, 6, 10}
POS = {1: (0, 0), 2: (0, 1), 3: (-2.6, 1), 5: (2.6, 1), 6: (-2.6, 2), 4: (0, 2), 10: (2.6, 2), 24: (-2.6, 4), 8: (-1.3, 3), 12: (1.3, 3.35),
       20: (2.6, 3), 120: (0, 5)}
ALT = ("A diagram of twelve framed numbers. The number 1 is at the bottom, with lines up to 3, 2 and 5. Lines go on to 6, 4 and 10, then to 8, 12, 20 and 24, "
       "and at the top is 120. The numbers 1, 2, 3, 4, 5, 6 and 10 are in circles, and 8, 12, 20, 24 and 120 are in shaded boxes.")


@figure("a15-frbg-complement", size=(FULL * 0.9, 3.1), alt=ALT)
def complement(c):
    for a, b in sorted(COVER):
        c.segment(POS[a], POS[b], color="muted", width=1.0)
    for n, (x, y) in POS.items():
        if n in ROUND:
            c.circle((x, y), 0.27, color="ink", width=1.0, fill="white")
        else:
            c.rounded_rect(x - 0.36, y - 0.25, x + 0.36, y + 0.25, 0.05, color="accent", width=1.2, fill=tint("accent", 0.8))
        c.label((x, y), str(n), pos="center", size="small")
