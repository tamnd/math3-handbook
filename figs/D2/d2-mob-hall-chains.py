"""D2, Chapter 9, fig:mob-hall-chains. The chains from the bottom to the top of the poset of fig:mob-recursion.

The method: the poset has the bottom 0, the atoms a, b, c, an element d above a and b, and a top 1 above d and c. The
program lists the chains 0 = u_0 < u_1 < ... < u_i = 1 (with strict steps in the order, not only covers), checks that
there are 1, 4 and 2 of lengths 1, 2 and 3, and that -1 + 4 - 2 = 1 is mu(0, 1) from the recursion.
"""

from mhb.figlib import FULL, figure, style

POS = {"0": (0, 0), "a": (-1, 1), "b": (0, 1), "c": (1, 1), "d": (-0.5, 2), "1": (0, 3)}
COVERS = [("0", "a"), ("0", "b"), ("0", "c"), ("a", "d"), ("b", "d"), ("d", "1"), ("c", "1")]


def up(s):
    out = set()
    for x, y in COVERS:
        if x == s:
            out |= {y} | up(y)
    return out


def chains(s):
    if s == "1":
        return [["1"]]
    return [[s] + ch for t in sorted(up(s)) for ch in chains(t)]


CHAINS = sorted(chains("0"), key=len)
COUNT = [sum(1 for ch in CHAINS if len(ch) - 1 == i) for i in (1, 2, 3)]
assert COUNT == [1, 4, 2]
MU = {"0": 1}
for t in "abcd1":
    MU[t] = -sum(MU[s] for s in MU if t in up(s))
assert MU["1"] == sum((-1) ** (len(ch) - 1) for ch in CHAINS) == 1
COLOUR = {1: "series1", 2: "series2", 3: "series3"}

ALT = ("Seven small copies of the six element poset in a row. In each one chain from the bottom to the top is drawn "
       "as a thick coloured path. The first copy has the chain of length 1 straight from the bottom to the top, "
       "with the sign minus 1. The next four have chains of length 2 through a, b, c or d, with the sign plus 1. "
       "The last two have chains of length 3 through a and d or through b and d, with the sign minus 1.")


@figure("d2-mob-hall-chains", size=(FULL, 1.5), alt=ALT)
def hall(c):
    x = 0.0
    last = 1
    for ch in CHAINS:
        n = len(ch) - 1
        if n != last:
            x += 0.6
            last = n
        for s, t in COVERS:
            c.segment((POS[s][0] + x, POS[s][1]), (POS[t][0] + x, POS[t][1]), color="light", width=style.CTRL)
        col = COLOUR[n]
        pts = [(POS[u][0] + x, POS[u][1]) for u in ch]
        if n == 1:
            pts.insert(1, (x + 0.5, 1.5))  # bend the step from 0 to 1 so that it misses b
        c.polyline(pts, color=col, width=style.CURVE * 1.6)
        for u, (px, py) in POS.items():
            c.point((px + x, py), color=col if u in ch else "muted", r=2.0 if u in ch else 1.4)
        c.label((x, -0.55), "+1" if n % 2 == 0 else "-1", pos="center", size="footnotesize", color=col)
        x += 2.7
