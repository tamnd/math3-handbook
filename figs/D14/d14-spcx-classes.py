"""D14, Chapter 3, fig:spcx-classes. The classes from L to EXP and the two pairs that are known to be different.

The program finds all pairs that are different by the two arcs and checks that the others are the open ones of the text.
"""

from itertools import combinations

from mhb.figlib import WIDE, figure, tint

CHAIN = ["L", "NL", "P", "NP", "PSPACE", "EXP"]
ARCS = [("NL", "PSPACE"), ("P", "EXP")]
AT = {k: i for i, k in enumerate(CHAIN)}
KNOWN = {(a, b) for a, b in combinations(CHAIN, 2)
         if any(AT[a] <= AT[u] and AT[v] <= AT[b] for u, v in ARCS)}
assert KNOWN == {("L", "PSPACE"), ("NL", "PSPACE"), ("L", "EXP"), ("NL", "EXP"), ("P", "EXP")}
assert ("L", "P") not in KNOWN and ("P", "PSPACE") not in KNOWN and ("PSPACE", "EXP") not in KNOWN

ALT = ("Six rounded boxes, one in the other, with left ends close together. From the smallest to the largest they "
       "are L, NL, P, NP, PSPACE and EXP, with the names from left to right. An arc above goes from NL to PSPACE, "
       "and an arc below goes from P to EXP. Each arc has the sign for not equal.")


@figure("d14-spcx-classes", size=(WIDE, 1.8), aspect="auto", alt=ALT)
def classes(c):
    right = [1.0, 2.1, 3.1, 4.3, 6.1, 7.7]
    name = [0.5, 1.55, 2.6, 3.7, 5.2, 6.9]
    for i in range(5, -1, -1):
        h = 0.55 + 0.17 * i
        c.rounded_rect(-0.06 * i, -h, right[i], h, 0.2, width=0.7, fill=tint("accent", 0.70 + 0.05 * i))
    for i, k in enumerate(CHAIN):
        c.label((name[i], 0), rf"\mathrm{{{k}}}", pos="center", size="small")
    for (a, b), side in zip(ARCS, (1, -1)):
        x0, x1 = name[AT[a]], name[AT[b]]
        pts = [(x0 + (x1 - x0) * s / 40, side * (0.24 + 1.65 * 4 * (s / 40) * (1 - s / 40))) for s in range(41)]
        for part in (pts[:19], pts[22:]):
            c.path(part, width=1.2, dash="dashed")
        c.label(((x0 + x1) / 2, side * 1.89), r"\neq", pos="center", size="normalsize")
