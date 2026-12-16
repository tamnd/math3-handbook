"""F3, Chapter 3, fig:wo-not-well. Two linear orders that are not well-orders.

Top: the integers, with the subset of negative integers marked; it has no least element. Bottom: the dyadic rationals
1, 1/2, 1/4, ... in [0, 1], a subset of the rationals in [0, 1] with no least element. The program checks that each
marked point has a marked point below it.
"""

from mhb.figlib import FULL, figure

Z = list(range(-6, 5))
NEG = [k for k in Z if k < 0]
DY = [2.0 ** -k for k in range(9)]
assert all(any(m < k for m in NEG) for k in NEG if k > min(Z))   # inside the drawn part
assert all(d / 2 in DY for d in DY[:-1])                          # each one has a smaller one after it
W = 10.0

ALT = ("Two number lines. The top one shows the integers from minus 6 to 4, with the negative integers in colour and an "
       "arrow to the left marked 'no least element'. The bottom one shows the interval from 0 to 1 with the points 1, "
       "one half, one quarter and so on in colour, crowding toward 0, with an arrow toward 0 marked 'no least "
       "element'.")


@figure("f3-wo-not-well", size=(FULL, 1.45), alt=ALT)
def not_well(c):
    s = W / (len(Z) + 1)
    y = 0.0
    c.segment((0, y), (W, y), color="muted")
    c.label((-0.2, y), r"\mathbb{Z}", pos="left")
    for i, k in enumerate(Z):
        x = s * (i + 1)
        c.point((x, y), color="accent" if k < 0 else "ink", r=1.5)
        c.label((x, y), str(k), pos="below", size="small")
    c.arrow((s * 1.6, y + 0.55), (s * 0.2, y + 0.55), color="accent")
    c.text((s * 1.9, y + 0.55), "no least element", pos="right", color="accent", size="small")
    y = -1.6
    c.segment((0, y), (W, y), color="muted")
    c.label((-0.2, y), r"\mathbb{Q} \cap [0, 1]", pos="left")
    c.tick((0, y), length=4)
    c.label((0, y), "0", pos="below", size="small")
    for d in DY:
        c.point((W * d, y), color="accent", r=1.5 if d > 0.02 else 0.9)
    for d, t in [(1, "1"), (0.5, r"\tfrac{1}{2}"), (0.25, r"\tfrac{1}{4}")]:
        c.label((W * d, y), t, pos="below", size="small")
    c.arrow((W * 0.2, y + 0.55), (W * 0.02, y + 0.55), color="accent")
    c.text((W * 0.23, y + 0.55), "no least element", pos="right", color="accent", size="small")
