"""D11, Chapter 6, fig:dbc-chains. The subsets of {1, 2, 3, 4} and the maximal chains through {1, 2}.

The sixteen subsets stand in five levels by size, with a line between two sets when one is the other with one
element added. A maximal chain climbs from the empty set to {1, 2, 3, 4}, one element at a time, so it is an order
of the four elements, and there are 4! = 24 of them. The chains through a set of size k number k! (4 - k)!; for
{1, 2} that is 2! 2! = 4, drawn thick. The method: the program builds the levels and the lines, lists the 24 chains
as orders of 1, 2, 3, 4, and checks that 4 of them pass through {1, 2} and that the sum over each level of the
chains through its sets is 24.
"""

import itertools
from math import comb, factorial

from mhb.figlib import FULL, figure, tint

N = 4
LEVELS = [[frozenset(c) for c in itertools.combinations(range(1, N + 1), k)] for k in range(N + 1)]
CHAINS = [[frozenset(o[:k]) for k in range(N + 1)] for o in itertools.permutations(range(1, N + 1))]
assert len(CHAINS) == factorial(N) == 24
S12 = frozenset({1, 2})
THROUGH = [ch for ch in CHAINS if S12 in ch]
assert len(THROUGH) == factorial(2) * factorial(N - 2) == 4
for k, lev in enumerate(LEVELS):
    assert len(lev) == comb(N, k)
    assert sum(sum(s in ch for ch in CHAINS) for s in lev) == 24
EDGES = [(a, b) for k in range(N) for a in LEVELS[k] for b in LEVELS[k + 1] if a < b]
assert len(EDGES) == 32

DX, DY = 0.62, 0.62
POS = {}
for k, lev in enumerate(LEVELS):
    for i, s in enumerate(lev):
        POS[s] = ((i - (len(lev) - 1) / 2) * DX, k * DY)
THICK = {(ch[k], ch[k + 1]) for ch in THROUGH for k in range(N)}


def name(s):
    return r"\varnothing" if not s else "".join(str(x) for x in sorted(s))


ALT = ("Sixteen subsets of 1, 2, 3, 4 in five rows by size, from the empty set at the bottom to 1234 at the top, "
       "joined by lines where one set is the other plus one element. The set 12 is shaded and has a heavy outline. "
       "Four paths from the bottom to the top pass through it, drawn thick: through 1 or 2 below it, and through 123 "
       "or 124 above it.")


@figure("d11-dbc-chains", size=(FULL, 2.6), alt=ALT)
def chains(c):
    for a, b in EDGES:
        on = (a, b) in THICK
        c.segment(POS[a], POS[b], color="accent" if on else tint("ink", 0.6), width=1.8 if on else 0.4)
    for s, p in POS.items():
        c.polygon([(p[0] - 0.2, p[1] - 0.1), (p[0] + 0.2, p[1] - 0.1), (p[0] + 0.2, p[1] + 0.1),
                   (p[0] - 0.2, p[1] + 0.1)], color="ink" if s == S12 else tint("ink", 0.5),
                  width=1.1 if s == S12 else 0.4, fill=tint("accent", 0.6) if s == S12 else "white")
        c.label(p, name(s), pos="center", size="scriptsize")
    c.label((2.6, 2.0 * DY), r"\text{4 of the } 4! = 24 \text{ maximal chains pass through } \{1, 2\}",
            pos="right", size="footnotesize")
    c.label((2.6, 1.4 * DY), r"2! \cdot 2! = 4", pos="right", size="footnotesize")
