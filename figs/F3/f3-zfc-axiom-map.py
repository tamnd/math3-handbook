"""F3, Chapter 1, fig:zfc-axiom-map. Which axioms of ZFC prove which: replacement with the empty set proves
separation, replacement with power set proves pairing, separation with any set proves the empty set, and infinity and
union stand on their own.

The program checks the pairing step on the sets it uses: the power set of the power set of the empty set has exactly
two elements, so replacement can send them to any two sets a and b.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, tint


def power(s):
    s = list(s)
    return frozenset(frozenset(c) for k in range(len(s) + 1) for c in combinations(s, k))


TWO = power(power(frozenset()))
assert len(TWO) == 2 and frozenset() in TWO

ROWS = [("Replacement + empty set", "Separation"), ("Replacement + power set", "Pairing"),
        ("Separation + any set", "Empty set")]
ALONE = ["Infinity", "Union"]
ALT = ("Three rows, each with a box on the left and a box on the right joined by an arrow. Replacement and the empty "
       "set point to separation. Replacement and power set point to pairing. Separation and any set point to the "
       "empty set. On the far right two grey boxes, infinity and union, have no arrows into them.")


@figure("f3-zfc-axiom-map", size=(FULL * 0.9, 1.9), alt=ALT)
def axiom_map(c):
    for k, (src, dst) in enumerate(ROWS):
        y = 2.4 - 1.2 * k
        c.rounded_rect(0, y - 0.4, 5.6, y + 0.4, 0.15, color="ink", width=0.6, fill="white")
        c.text((2.8, y), src)
        c.rounded_rect(7.2, y - 0.4, 10.4, y + 0.4, 0.15, color="accent", width=0.6, fill=tint("accent", 0.88))
        c.text((8.8, y), dst, color="accent")
        c.arrow((5.7, y), (7.1, y), width=0.6)
    for k, name in enumerate(ALONE):
        y = 1.8 - 1.2 * k
        c.rounded_rect(11.4, y - 0.4, 14.0, y + 0.4, 0.15, color="muted", width=0.6, fill="white")
        c.text((12.7, y), name, color="muted")
    c.text((12.7, 2.75), "not proved", size="footnotesize", color="muted")
