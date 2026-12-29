"""D13, Chapter 6, fig:mfl-complements. The pentagon N_5 with the element b, its complements a < c, and the
products mu(0, x) mu(y, 1) for the pairs x <= y of complements.
Checked: N_5 is 0 < a < c < 1 and 0 < b < 1; the complements of b are a and c; mu(0, x) is 1, -1, 0, -1, 1 at
0, a, c, b, 1 and mu(x, 1) is 1, 0, -1, -1, 1 at 0, a, c, b, 1 (from the recursion); the pairs give 0, 1, 0, and
their sum is mu(0, 1) = 1."""

from mhb.figlib import FULL, figure

EL = ["0", "a", "c", "b", "1"]
LEQ = {(x, y) for x in EL for y in EL if x == y or x == "0" or y == "1" or (x, y) == ("a", "c")}


def leq(x, y):
    return (x, y) in LEQ


def meet(x, y):
    return max((z for z in EL if leq(z, x) and leq(z, y)), key=lambda z: sum(leq(w, z) for w in EL))


def join(x, y):
    return min((z for z in EL if leq(x, z) and leq(y, z)), key=lambda z: sum(leq(w, z) for w in EL))


UP = {}
DOWN = {}
for x in ["0", "a", "b", "c", "1"]:
    UP[x] = 1 if x == "0" else -sum(UP[z] for z in EL if z != x and leq(z, x))
for x in ["1", "c", "b", "a", "0"]:
    DOWN[x] = 1 if x == "1" else -sum(DOWN[z] for z in EL if z != x and leq(x, z))
assert [UP[x] for x in EL] == [1, -1, 0, -1, 1] and [DOWN[x] for x in EL] == [1, 0, -1, -1, 1]
COMP = [x for x in EL if meet(x, "b") == "0" and join(x, "b") == "1"]
assert COMP == ["a", "c"]
PAIRS = [(x, y) for x in COMP for y in COMP if leq(x, y)]
assert PAIRS == [("a", "a"), ("a", "c"), ("c", "c")]
assert [UP[x] * DOWN[y] for x, y in PAIRS] == [0, 1, 0] and sum(UP[x] * DOWN[y] for x, y in PAIRS) == UP["1"] == 1

AT = {"0": (0.0, 0.0), "a": (-0.8, 1.0), "c": (-0.8, 2.0), "b": (0.8, 1.5), "1": (0.0, 3.0)}
NAME = {"0": r"\hat{0}", "1": r"\hat{1}", "a": "a", "b": "b", "c": "c"}
POS = {"0": "below", "1": "above", "a": "left", "c": "left", "b": "right"}
EDGES = [("0", "a"), ("a", "c"), ("c", "1"), ("0", "b"), ("b", "1")]

ALT = ("Left: the pentagon with bottom, top, a chain a below c on the left and b alone on the right; b is hollow and a "
       "and c are large dots. Right: the pairs (a, a) with product minus 1 times 0 equal to 0, (a, c) with product minus "
       "1 times minus 1 equal to 1, and (c, c) with product 0 times minus 1 equal to 0; the sum is 1.")


def num(v):
    return "{%d}" % v if v >= 0 else "({%d})" % v


@figure("d13-mfl-complements", size=(FULL * 0.75, 2.4), aspect="equal", alt=ALT)
def draw(c):
    for x, y in EDGES:
        c.segment(AT[x], AT[y], width=0.4, color="muted")
    for x, xy in AT.items():
        big = x in COMP
        c.point(xy, label=NAME[x], pos=POS[x], r=1.9 if big else 1.5, color="accent" if big else "ink",
                hollow=x == "b", lcolor="ink", size="scriptsize", halo=True)
    x0 = 1.9
    for i, (x, y) in enumerate(PAIRS):
        c.label((x0, 2.5 - 0.7 * i), r"(%s, %s)\quad %s \cdot %s = {%d}" % (x, y, num(UP[x]), num(DOWN[y]),
                UP[x] * DOWN[y]), pos="right", size="scriptsize")
    c.label((x0, 2.5 - 0.7 * 3), r"\text{sum}\quad {1}", pos="right", size="scriptsize")
