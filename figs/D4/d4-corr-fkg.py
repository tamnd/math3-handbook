"""D4, Chapter 8, fig:corr-fkg. A log-supermodular measure on the subsets of {1, 2, 3}, as weights on the cube.

Panel (a) is the path 1 - 2 - 3. Panel (b) gives each set S the weight w(S) = 2^e(S), where e(S) is the number of
edges of the path with both ends in S; the measure is mu(S) = w(S)/13. The two sets 13 and 123, which hold both 1
and 3, are in the accent. The method: the program computes the weights, checks that they sum to 13, that
w(S) w(T) <= w(S | T) w(S & T) for all 64 pairs, that the inequality is strict for S = 1 and T = 2, where
1 * 1 < 2 * 1, so that mu is not a product measure, and that mu(1 in S) = mu(3 in S) = 8/13 and
mu(1 and 3 in S) = 5/13 >= 64/169.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style

POS = {(): (0, 0), (1,): (-1, 1), (2,): (0, 1), (3,): (1, 1), (1, 2): (-1, 2), (1, 3): (0, 2), (2, 3): (1, 2),
       (1, 2, 3): (0, 3)}
SETS = [frozenset(s) for s in POS]
AT = {frozenset(s): p for s, p in POS.items()}
EDGES = [(s, t) for s in SETS for t in SETS if s < t and len(t) == len(s) + 1]
PATH = [(1, 2), (2, 3)]
W = {s: 2 ** sum(1 for i, j in PATH if i in s and j in s) for s in SETS}
TOTAL = sum(W.values())
assert TOTAL == 13
assert all(W[s] * W[t] <= W[s | t] * W[s & t] for s in SETS for t in SETS)
MU = {s: Fraction(W[s], TOTAL) for s in SETS}
one, two = frozenset([1]), frozenset([2])
assert W[one] * W[two] == 1 < 2 == W[one | two] * W[frozenset()]
P1 = sum(MU[s] for s in SETS if 1 in s)
P3 = sum(MU[s] for s in SETS if 3 in s)
P13 = sum(MU[s] for s in SETS if {1, 3} <= s)
assert P1 == P3 == Fraction(8, 13) and P13 == Fraction(5, 13) >= P1 * P3 == Fraction(64, 169)


def name(s):
    return r"\emptyset" if not s else "".join(str(i) for i in sorted(s))


ALT = ("(a) A path of three dots 1, 2 and 3. (b) The diagram of the eight subsets of {1, 2, 3}, each with a "
       "weight: 1 for the empty set, 1, 2, 3 and 13; 2 for 12 and 23; 4 for 123. The dots 13 and 123 are in a "
       "second color.")


@figure("d4-corr-fkg", size=(FULL, 2.2), panels=2, share=False, ratios=(0.6, 1.4), alt=ALT)
def fkg(a, b):
    pts = {1: (0, 0), 2: (1, 0), 3: (2, 0)}
    for i, j in PATH:
        a.segment(pts[i], pts[j], width=style.VECTOR)
    for i, p in pts.items():
        a.point(p, str(i), pos="below", r=2.4)
    a.caption = "the path"
    for s, t in EDGES:
        b.segment(AT[s], AT[t], color="muted", width=style.CTRL)
    for s in SETS:
        hot = {1, 3} <= s
        b.point(AT[s], name(s), pos="left", color="accent" if hot else "ink", r=2.4, size="footnotesize")
        b.label(AT[s], str(W[s]), pos="right", color="accent" if hot else "muted", size="footnotesize")
    b.caption = r"the weights $2^{e(S)}$"
