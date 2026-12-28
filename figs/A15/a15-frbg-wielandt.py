"""A15, Chapter 6, fig:frbg-wielandt. The elements of S_4, the conjugates of H minus M for H = D_4 and M = V_4, and the rest."""

from itertools import permutations

from mhb.figlib import WIDE, figure, tint

G = list(permutations(range(4)))


def mul(a, b):
    return tuple(a[b[x]] for x in range(4))


def inv(a):
    return tuple(a.index(x) for x in range(4))


def close(gens):
    s = {(0, 1, 2, 3)}
    while True:
        t = s | {mul(g, x) for g in gens for x in s}
        if t == s:
            return s
        s = t


def cycles(a):
    seen, out = set(), ""
    for x in range(4):
        if x not in seen:
            cyc = [x]
            while a[cyc[-1]] != x:
                cyc.append(a[cyc[-1]])
            seen |= set(cyc)
            if len(cyc) > 1:
                out += "(" + r"\ ".join(str(y + 1) for y in cyc) + ")"
    return out or "1"


def order(a):
    n, b = 1, a
    while b != (0, 1, 2, 3):
        n, b = n + 1, mul(a, b)
    return n


H = close([(1, 2, 3, 0), (2, 1, 0, 3)])
M = {a for a in H if a == (0, 1, 2, 3) or (order(a) == 2 and all(a[x] != x for x in range(4)))}
assert len(H) == 8 and len(M) == 4
SETS = {frozenset(mul(mul(g, d), inv(g)) for d in H - M) for g in G}
assert len(SETS) == 3 and len(frozenset().union(*SETS)) == 12
REST = set(G) - frozenset().union(*SETS)
assert REST == {a for a in G if sum(a[i] > a[j] for i in range(4) for j in range(i, 4)) % 2 == 0} and M <= REST
OUTER = frozenset(H - M)
ROWS = [sorted(s, key=lambda a: (order(a), a)) for s in sorted(SETS - {OUTER}, key=sorted)] + [sorted(OUTER, key=lambda a: (order(a), a)), sorted(M)]
THREE = sorted(REST - M)
ROWS += [THREE[:4], THREE[4:]]
assert len(ROWS) == 6 and sum(map(len, ROWS)) == 24
ALT = ("A table with six rows and four columns, with the elements of the symmetric group on four letters. Each of the first three rows has "
       "two transpositions and two cycles of length four. The fourth row has 1 and the three products of two transpositions, and the last two rows have the eight "
       "cycles of length three. The last three rows are shaded. A thick frame surrounds the third and the fourth row.")


@figure("a15-frbg-wielandt", size=(WIDE, 2.7), alt=ALT)
def wielandt(c):
    w, h = 1.75, 0.55
    for r, row in enumerate(ROWS):
        for k, a in enumerate(row):
            x, y = k * w, -r * h
            c.path([(x, y), (x + w, y), (x + w, y - h), (x, y - h)], closed=True, color="muted", width=0.5,
                   fill=tint("accent", 0.8) if a in REST else "white")
            c.label((x + w / 2, y - h / 2), cycles(a), pos="center", size="small")
    c.path([(0, -2 * h), (4 * w, -2 * h), (4 * w, -4 * h), (0, -4 * h)], closed=True, color="ink", width=1.8)
    c.label((-0.1, -2.5 * h), r"H \setminus M", pos="left", size="small")
    c.label((-0.1, -3.5 * h), "M", pos="left", size="small")
    c.brace((4 * w + 0.12, -3 * h), (4 * w + 0.12, -6 * h), "N", size="small")
    for r in (0, 1):
        c.label((-0.1, -(r + 0.5) * h), r"g(H \setminus M)g^{-1}", pos="left", size="small", color="muted")
