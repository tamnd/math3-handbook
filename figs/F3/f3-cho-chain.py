"""F3, Chapter 7, fig:cho-chain. A poset with a chain and an upper bound.

The poset is the set of the subsets of {1, 2, 3}, ordered by inclusion, drawn as a Hasse diagram by size. The chain
{}, {1}, {1, 2} is in colour, and its upper bounds are {1, 2} and {1, 2, 3}.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

U = (1, 2, 3)
SUBS = [frozenset(s) for k in range(4) for s in combinations(U, k)]
CHAIN = [frozenset(), frozenset({1}), frozenset({1, 2})]
assert all(a <= b or b <= a for a in CHAIN for b in CHAIN)
UPPER = [s for s in SUBS if all(a <= s for a in CHAIN)]
assert UPPER == [frozenset({1, 2}), frozenset({1, 2, 3})]


def pos(s):
    same = [t for t in SUBS if len(t) == len(s)]
    i = same.index(s)
    return (1.3 * (i - (len(same) - 1) / 2), 0.9 * len(s))


def name(s):
    return r"\{" + ", ".join(str(x) for x in sorted(s)) + r"\}" if s else r"\emptyset"


ALT = ("A Hasse diagram of the eight subsets of {1, 2, 3}, by size from the empty set at the bottom to {1, 2, 3} at the "
       "top. The chain empty set, {1}, {1, 2} and its edges are in colour. The top element {1, 2, 3} has a ring: it is "
       "an upper bound of the chain, and so is {1, 2}.")


@figure("f3-cho-chain", size=(FULL * 0.55, 3.0), alt=ALT)
def chain(c):
    for a in SUBS:
        for b in SUBS:
            if a < b and len(b) == len(a) + 1:
                on = a in CHAIN and b in CHAIN
                c.polyline([pos(a), pos(b)], color="accent" if on else "muted", width=1.0 if on else 0.4)
    for s in SUBS:
        on = s in CHAIN
        c.point(pos(s), r=2.0 if on else 1.4, color="accent" if on else "ink")
        left = pos(s)[0] < -1.0
        top = len(s) == len(U)
        c.label(pos(s), name(s), pos="left" if left else "right", size="scriptsize", gap=9.5 if top else 2.2)
    c.circle(pos(frozenset(U)), 0.12, color="ink", width=0.5)
