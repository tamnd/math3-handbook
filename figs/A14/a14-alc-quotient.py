"""A14, Chapter 6, fig:alc-quotient. The congruence alpha of N5, which joins a and b, and the quotient N5/alpha drawn
as 2 x 2. Checked: alpha is the kernel of the map N5 -> 2 x 2 of the text, it respects the join and the meet computed
from the order of N5, and the quotient order on its four classes is the order of 2 x 2."""

from itertools import product

from mhb.figlib import figure

N5 = {"0": [], "a": ["0"], "b": ["a"], "c": ["0"], "1": ["b", "c"]}
AT = {"0": (0, 0), "a": (-0.75, 0.67), "b": (-0.75, 1.33), "c": (0.75, 1), "1": (0, 2)}
F = {"0": (0, 0), "a": (1, 0), "b": (1, 0), "c": (0, 1), "1": (1, 1)}


def order(covers):
    le = {(x, x) for x in covers} | {(y, x) for x in covers for y in covers[x]}
    while True:
        new = le | {(x, z) for (x, y) in le for (y2, z) in le if y == y2}
        if new == le:
            return le
        le = new


LE = order(N5)


def join(x, y):
    ups = [z for z in N5 if (x, z) in LE and (y, z) in LE]
    (j,) = [z for z in ups if all((z, w) in LE for w in ups)]
    return j


def meet(x, y):
    downs = [z for z in N5 if (z, x) in LE and (z, y) in LE]
    (m,) = [z for z in downs if all((w, z) in LE for w in downs)]
    return m


def pjoin(u, v):
    return tuple(max(s, t) for s, t in zip(u, v))


def pmeet(u, v):
    return tuple(min(s, t) for s, t in zip(u, v))


assert all(F[join(x, y)] == pjoin(F[x], F[y]) and F[meet(x, y)] == pmeet(F[x], F[y]) for x, y in product(N5, N5))
ALPHA = {(x, y) for x, y in product(N5, N5) if F[x] == F[y]}
assert {frozenset(p) for p in ALPHA if p[0] != p[1]} == {frozenset("ab")}
assert all(((join(x, z), join(y, z)) in ALPHA and (meet(x, z), meet(y, z)) in ALPHA) for (x, y) in ALPHA for z in N5)
assert len(set(F.values())) == 4

Q_AT = {(0, 0): (0, 0), (1, 0): (-0.75, 1), (0, 1): (0.75, 1), (1, 1): (0, 2)}
Q_NAME = {(0, 0): r"\{0\}", (1, 0): r"\{a, b\}", (0, 1): r"\{c\}", (1, 1): r"\{1\}"}

ALT = ("Left: the pentagon N5 with 0 at the bottom, a and b on the left, c on the right and 1 at the top; a and b "
       "lie in one colored region. Right: a square of four points, the classes {0} at the bottom, {a, b} on the "
       "left, {c} on the right and {1} at the top.")


@figure("a14-alc-quotient", size=(3.2, 1.6), panels=2, cols=2, alt=ALT)
def quotient(c1, c2):
    (ax, ay), (bx, by) = AT["a"], AT["b"]
    c1.region([(ax - 0.2, ay - 0.2), (ax + 0.2, ay - 0.2), (bx + 0.2, by + 0.2), (bx - 0.2, by + 0.2)])
    for x in N5:
        for y in N5[x]:
            c1.segment(AT[y], AT[x], color="ink", width=0.6)
    for x, p in AT.items():
        c1.point(p, label=x, pos="left" if p[0] < 0 else "right", r=2.0, halo=True)
    for u in Q_AT:
        for v in Q_AT:
            if u != v and all(s <= t for s, t in zip(u, v)) and sum(v) - sum(u) == 1:
                c2.segment(Q_AT[u], Q_AT[v], color="ink", width=0.6)
    for u, p in Q_AT.items():
        c2.point(p, label=Q_NAME[u], pos="left" if p[0] < 0 else "right", r=2.0, halo=True,
                 color="accent" if u == (1, 0) else "ink")
