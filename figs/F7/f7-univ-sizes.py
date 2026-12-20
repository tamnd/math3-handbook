"""F7, Chapter 10, fig:univ-sizes. The universes of Lean as stages of the cumulative hierarchy of sets.

The hierarchy is drawn as a V, with V_0 = ∅ at the bottom. The program builds the first stages V_0, ..., V_4 as
frozensets, checks that V_2 = {∅, {∅}} has two members, the two truth values that model Prop, that V_n is a member
of V_(n+1), and writes the sizes 0, 1, 2, 4, 16 by the low stages. Three cuts higher up stand for V at the
inaccessible cardinals κ_0 < κ_1 < κ_2, which model Type, Type 1 and Type 2.
"""

from itertools import combinations

from mhb.figlib import FULL, figure


def powerset(s):
    items = list(s)
    return frozenset(frozenset(c) for r in range(len(items) + 1) for c in combinations(items, r))


V = [frozenset()]
for _ in range(4):
    V.append(powerset(V[-1]))
EMPTY = frozenset()
assert V[2] == frozenset({EMPTY, frozenset({EMPTY})})
assert all(V[n] in V[n + 1] for n in range(4))
SIZES = [len(v) for v in V]
assert SIZES == [0, 1, 2, 4, 16]

H = 2.6
CX, BOT, TOP, W = 2.3, 0.1, 2.45, 1.3
LOW = [0.1, 0.26, 0.42, 0.58, 0.74]
CUTS = [(1.25, r"V_{\kappa_0} = \mathrm{Type}"), (1.7, r"V_{\kappa_1} = \mathrm{Type}\ 1"),
        (2.15, r"V_{\kappa_2} = \mathrm{Type}\ 2")]
ALT = ("A V shape, the cumulative hierarchy of sets, with V 0 at the bottom tip. Short ticks near the tip mark the "
       "stages V 0 to V 4 with their sizes 0, 1, 2, 4 and 16. The stage V 2 is marked Prop = {empty set, {empty "
       "set}}, the two truth values. Three cuts higher up are marked V kappa 0 = Type, V kappa 1 = Type 1 and V "
       "kappa 2 = Type 2, with the note: inaccessible cardinals, each stage a member of the next.")


def half(y):
    return W * (y - BOT) / (TOP - BOT)


@figure("f7-univ-sizes", size=(FULL, H), alt=ALT)
def sizes(c):
    c.view(0, FULL, 0, H)
    c.path([(CX - W, TOP), (CX, BOT), (CX + W, TOP)], color="muted", width=0.6)
    for n, y in enumerate(LOW):
        y = BOT + y
        c.segment((CX - half(y), y), (CX + half(y), y), color="muted", width=0.4)
        c.label((CX + half(y) + 0.05, y), rf"|V_{n}| = {SIZES[n]}", pos="right", size="scriptsize",
                color="muted", gap=0)
    y2 = BOT + LOW[2]
    c.segment((CX - half(y2), y2), (CX + half(y2), y2), color="series2", width=0.7)
    c.label((CX - half(y2) - 0.1, y2), r"\mathrm{Prop} = \{\varnothing, \{\varnothing\}\}", pos="left",
            size="footnotesize", color="series2", gap=0)
    for y, tex in CUTS:
        c.segment((CX - half(y), y), (CX + half(y), y), color="series1", width=0.7)
        c.label((CX + half(y) + 0.08, y), tex, pos="right", size="footnotesize", color="series1", gap=0)
    c.text((CX - W + 0.1, CUTS[1][0]), "inaccessible cardinals", pos="left", size="scriptsize", color="muted")
    c.text((CX - W + 0.1, CUTS[1][0] - 0.17), "each stage a member of the next", pos="left", size="scriptsize",
           color="muted")
