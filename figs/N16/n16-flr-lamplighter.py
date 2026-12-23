"""N16, Chapter 12, fig:flr-lamplighter. x = ({-2, 0, 3}, 1) of the lamplighter group and the products xt and
xa. A drawing without data. The program computes the products from the rule (A, k)(B, l) = (A + (B + k), k + l), with +
for the symmetric difference of sets.
"""

from mhb.figlib import FULL, figure


def mul(x, y):
    return (x[0] ^ frozenset(b + x[1] for b in y[0]), x[1] + y[1])


T, A = (frozenset(), 1), (frozenset({0}), 0)
X = (frozenset({-2, 0, 3}), 1)
ROWS = [("x", X), ("xt", mul(X, T)), ("xa", mul(X, A))]
assert ROWS[1][1] == (frozenset({-2, 0, 3}), 2) and ROWS[2][1] == (frozenset({-2, 0, 1, 3}), 1)
LO, HI = -4, 5

ALT = ("Three rows of ten lamps at the places from -4 to 5. In the first row the lamps -2, 0 and 3 are dark and the "
       "triangle is under 1. In the second row the same lamps are dark and the triangle is under 2. In the third row "
       "the lamp 1 is dark too, and the triangle is under 1.")


@figure("n16-flr-lamplighter", size=(FULL * 0.95, 1.9), alt=ALT)
def lamplighter(s):
    for r, (name, (lamps, place)) in enumerate(ROWS):
        y = -1.45 * r
        s.segment((LO - 0.6, y), (HI + 0.6, y), color="muted", width=0.5, layer=1)
        for k in range(LO, HI + 1):
            s.circle((k, y), 0.24, color="ink", width=0.6, fill="accent" if k in lamps else "white")
        s.polygon([(place, y - 0.36), (place - 0.22, y - 0.76), (place + 0.22, y - 0.76)], fill="ink", width=0.4)
        s.label((LO - 0.8, y), name, pos="left", size="small")
    for k in range(LO, HI + 1):
        s.label((k, 0.34), str(k), pos="above", size="scriptsize")
