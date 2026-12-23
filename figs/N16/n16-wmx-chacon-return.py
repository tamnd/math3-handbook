"""N16, Chapter 4, fig:wmx-chacon-return. A level L of the tower of height 4 inside the tower of height 13.

The map of the tower of height 13 moves each level onto the next one. The program asserts that the thirds of the level
L = [2/9, 4/9) are the levels 1, 5 and 10, so that the left third returns after 4 steps and the middle third after 5.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, tint

W1, W2, I = Fr(2, 9), Fr(2, 27), 1
T1 = [Fr(0), Fr(2, 9), Fr(2, 3), Fr(4, 9)]
T2 = T1 + [a + W2 for a in T1] + [Fr(8, 9)] + [a + 2 * W2 for a in T1]
assert len(T2) == 13 and T1[I] == W1
HIT = [i for i, a in enumerate(T2) if W1 <= a < 2 * W1]
assert HIT == [I, 4 + I, 9 + I] and HIT[1] - HIT[0] == 4 and HIT[2] - HIT[1] == 5

ALT = ("Left, a tower of four bars, whose second bar L is cut into three parts. Right, a tower of thirteen bars, in "
       "which three bars from L are dark. An arrow of 4 steps joins the first two, and an arrow of 5 steps joins the "
       "last two. A grey bar, the new spacer, lies between them.")


@figure("n16-wmx-chacon-return", size=(FULL * 0.9, 2.9), aspect="auto", alt=ALT)
def back(c):
    pale, dark, grey = tint("accent", 0.82), tint("accent", 0.15), tint("ink", 0.55)

    def bar(x, w, y, fill):
        c.polygon([(x, y), (x + w, y), (x + w, y + 0.74), (x, y + 0.74)], fill=fill, color="ink", width=0.6)

    for i in range(4):
        bar(0, 2.7, i, tint("accent", 0.35) if i == I else pale)
    for j in (1, 2):
        c.segment((0.9 * j, I), (0.9 * j, I + 0.74), color="ink", width=0.8)
    c.label((0, I + 0.37), "L", pos="left", gap=5)
    c.label((1.35, -0.1), "h_1 = 4", pos="below", size="footnotesize", gap=3)
    x = 5.0
    for i in range(13):
        bar(x, 0.9, i, dark if i in HIT else grey if i == 8 else pale)
    c.label((x + 0.45, -0.1), "h_2 = 13", pos="below", size="footnotesize", gap=3)
    for (a, b), word in zip(zip(HIT, HIT[1:]), ("4 steps", "5 steps")):
        y0, y1 = a + 0.42, b + 0.32
        pts = [(x + 0.9 + 0.08 + 0.75 * (4 * s / 40 * (1 - s / 40)) ** 0.7, y0 + (y1 - y0) * s / 40) for s in range(41)]
        c.curve(pts[:-3], color="ink", width=1.0)
        c.arrow(pts[-4], pts[-1], color="ink", width=1.0)
        c.text((x + 1.75, (y0 + y1) / 2), word, pos="right", size="footnotesize", gap=3)
    for i, word in zip(HIT, ("left third of", "middle third of", "right third of")):
        c.label((x, i + 0.37), rf"\text{{{word} }}L", pos="left", size="scriptsize", gap=4)
    c.text((x, 8.37), "new spacer", pos="left", size="scriptsize", gap=4)
