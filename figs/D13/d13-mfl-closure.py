"""D13, Chapter 6, fig:mfl-closure. A closure operator on the subsets of {1, 2, 3} and its closed sets.
Checked: the closure of the empty set is the empty set and the closure of X != {} is X | {3}; it is extensive,
monotone and idempotent; the closed sets are {}, 3, 13, 23, 123; mu(0, z) in B_3 is (-1)^|z|; mu_Q(0, w) is 1, -1,
0, 0, 0 by the recursion in Q; for each closed w the values mu(0, z) with closure w add up to mu_Q(0, w)."""

from itertools import combinations

from mhb.figlib import FULL, figure

E = (1, 2, 3)
SETS = [frozenset(s) for k in range(4) for s in combinations(E, k)]


def clo(s):
    return s | {3} if s else s


assert all(s <= clo(s) and clo(clo(s)) == clo(s) for s in SETS)
assert all(clo(s) <= clo(t) for s in SETS for t in SETS if s <= t)
Q = [s for s in SETS if clo(s) == s]
MUB = {s: (-1) ** len(s) for s in SETS}
MUQ = {}
for w in sorted(Q, key=len):
    MUQ[w] = 1 if not w else -sum(MUQ[v] for v in Q if v < w)
assert [MUQ[w] for w in Q] == [1, -1, 0, 0, 0]
assert all(sum(MUB[z] for z in SETS if clo(z) == w) == MUQ[w] for w in Q)


def name(s):
    return r"\varnothing" if not s else "".join(map(str, sorted(s)))


AT = {frozenset(): (0.0, 0.0), frozenset({1, 2, 3}): (0.0, 3.0)}
for i, s in enumerate([{1}, {2}, {3}]):
    AT[frozenset(s)] = (-1.1 + 1.1 * i, 1.0)
for i, s in enumerate([{1, 2}, {1, 3}, {2, 3}]):
    AT[frozenset(s)] = (-1.1 + 1.1 * i, 2.0)
POS = {"": "below", "1": "left", "2": "below right", "3": "right", "12": "left", "13": "above right", "23": "right",
       "123": "above"}
EDGES = [(s, t) for s in SETS for t in SETS if s < t and len(t) == len(s) + 1]
THICK = {(s, clo(s)) for s in SETS if clo(s) != s}
assert all(e in EDGES for e in THICK) and len(THICK) == 3
X0 = 3.4
QAT = {frozenset(): (X0, 0.0), frozenset({3}): (X0, 1.0), frozenset({1, 3}): (X0 - 0.55, 2.0),
       frozenset({2, 3}): (X0 + 0.55, 2.0), frozenset({1, 2, 3}): (X0, 3.0)}
QPOS = {"": "below", "3": "right", "13": "left", "23": "right", "123": "above"}
QEDGES = [(s, t) for s in Q for t in Q if s < t and not any(s < u < t for u in Q)]

ALT = ("Left: the eight subsets of 1, 2, 3 as a cube, labelled with the values 1, minus 1, minus 1, minus 1, 1, 1, 1, "
       "minus 1 by size; thick lines join 1 to 13, 2 to 23 and 12 to 123. Right: the closed sets, the empty set, 3, 13, "
       "23 and 123, with the values 1, minus 1, 0, 0, 0.")


def lab(s, v):
    return r"%s{:}\,{%d}" % (name(s), v)


@figure("d13-mfl-closure", size=(FULL * 0.8, 2.6), aspect="equal", alt=ALT)
def draw(c):
    for s, t in EDGES:
        thick = (s, t) in THICK
        c.segment(AT[s], AT[t], width=1.6 if thick else 0.4, color="accent" if thick else "muted")
    for s, xy in AT.items():
        closed = s in Q
        c.point(xy, label=lab(s, MUB[s]), pos=POS["".join(map(str, sorted(s)))], r=1.9 if closed else 1.4,
                color="ink", lcolor="ink", size="scriptsize", halo=True)
    for s, t in QEDGES:
        c.segment(QAT[s], QAT[t], width=0.4, color="muted")
    for s, xy in QAT.items():
        c.point(xy, label=lab(s, MUQ[s]), pos=QPOS["".join(map(str, sorted(s)))], r=1.9, color="ink", lcolor="ink",
                size="scriptsize", halo=True)
