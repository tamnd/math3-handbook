"""F8, Chapter 9, fig:frai-boolean. The Boolean algebras with 2, 4 and 8 elements, each inside the next.

The algebra with 2^n elements is the set of the subsets of {1, ..., n}. The embedding of one algebra into the next
sends a set to its preimage under a surjection s of the points: s(1) = s(2) = 1 for the first, and s(1) = 1, s(2) =
s(3) = 2 for the second. The program checks that each embedding is injective and keeps unions, complements, 0 and 1,
and that it splits exactly one atom into two.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

SURJ = [{1: 1, 2: 1}, {1: 1, 2: 2, 3: 2}]


def subsets(n):
    pts = range(1, n + 1)
    return [frozenset(c) for k in range(n + 1) for c in combinations(pts, k)]


def embed(s, x):
    return frozenset(p for p in s if s[p] in x)


for n, s in enumerate(SURJ, start=1):
    small, big = subsets(n), frozenset(range(1, n + 2))
    assert sorted(set(s.values())) == list(range(1, n + 1)) and set(s) == big
    imgs = [embed(s, x) for x in small]
    assert len(set(imgs)) == len(small) and embed(s, frozenset()) == frozenset()
    assert embed(s, frozenset(range(1, n + 1))) == big
    for x in small:
        assert embed(s, frozenset(range(1, n + 1)) - x) == big - embed(s, x)
        for y in small:
            assert embed(s, x | y) == embed(s, x) | embed(s, y)
    sizes = sorted(len(embed(s, frozenset({p}))) for p in range(1, n + 1))
    assert sizes == [1] * (n - 1) + [2]

ALT = ("Three diagrams of subsets from left to right: the empty set and {1}; the four subsets of {1, 2} as a diamond; "
       "the eight subsets of {1, 2, 3} as a cube, each joined to the sets with one more point. Arrows go from each "
       "diagram to the next. Under each diagram its atoms 1, then 1 and 2, then 1, 2 and 3 stand in a column, with "
       "arrows from the atoms of each algebra to the atoms of the one before: 1 and 2 go to 1; then 1 goes to 1 and "
       "2 and 3 go to 2.")

CX = {1: 0.0, 2: 2.6, 3: 5.6}
H = 2.4


def place(n, x):
    k = len(x)
    row = [y for y in subsets(n) if len(y) == k]
    w = {1: 0.0, 2: 1.2, 3: 1.8}[n] if 0 < k < n else 0.0
    i = row.index(x)
    dx = 0.0 if len(row) == 1 else -w / 2 + w * i / (len(row) - 1)
    return (CX[n] + dx, H * k / n)


def name(x):
    return r"\varnothing" if not x else "".join(str(p) for p in sorted(x))


@figure("f8-frai-boolean", size=(FULL * 0.8, 3.0), alt=ALT)
def boolean(c):
    for n in (1, 2, 3):
        sets = subsets(n)
        for x in sets:
            for y in sets:
                if x < y and len(y) == len(x) + 1:
                    c.segment(place(n, x), place(n, y), color="muted", width=0.6)
        for x in sets:
            c.label(place(n, x), name(x), pos="center", size="scriptsize", halo=True)
        for p in range(1, n + 1):
            c.point((CX[n], -0.6 - 0.45 * (p - 1)), r=1.8, color="accent")
            c.label((CX[n], -0.6 - 0.45 * (p - 1)), str(p), pos="right", size="scriptsize", gap=3)
    for n, s in enumerate(SURJ, start=1):
        c.arrow((CX[n] + 0.75, H / 2), (CX[n + 1] - 1.25, H / 2), color="ink", width=0.6)
        for p, q in s.items():
            c.arrow((CX[n + 1] - 0.15, -0.6 - 0.45 * (p - 1)), (CX[n] + 0.45, -0.6 - 0.45 * (q - 1)),
                    color="accent", width=0.5)
