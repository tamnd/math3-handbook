"""T5, Chapter 3, fig:lhen-ends. Orders at 3 of the coefficients of two quartic polynomials.

Left: x^4 + 3x^3 + 9x^2 + 3x + 3, irreducible by Eisenstein's argument. Right: 3x^4 + 9x^3 + x^2 + 3x + 9, which has its
only unit coefficient in the middle. The program checks the orders and the two statements.
"""

from mhb.figlib import FULL, figure, tint

LEFT, RIGHT = [3, 3, 9, 3, 1], [9, 3, 1, 9, 3]


def order(a):
    k = 0
    while a % 3 == 0:
        a, k = a // 3, k + 1
    return k


VL, VR = [order(a) for a in LEFT], [order(a) for a in RIGHT]
assert VL == [1, 1, 2, 1, 0] and VR == [2, 1, 0, 2, 1]
assert VL[4] == 0 and all(v >= 1 for v in VL[:4]) and VL[0] == 1
assert min(VL) == min(VL[0], VL[4]) and min(VR) < min(VR[0], VR[4])

ALT = ("Two diagrams with the index of the coefficient from 0 to 4 and its order at 3, order 0 at the top. Left the "
       f"orders are {', '.join(map(str, VL))}, and the highest point is at the end with index 4. Right the orders are "
       f"{', '.join(map(str, VR))}, and the highest point is at index 2, above the dashed level of the larger end.")


@figure("t5-lhen-ends", size=(FULL, 2.1), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.0, 11.4, -3.75, 0.95)
    for x0, vs, cs in ((0.0, VL, LEFT), (6.6, VR, RIGHT)):
        for v in range(3):
            c.segment((x0 - 0.4, -v), (x0 + 4.4, -v), color="light", width=0.5)
            c.label((x0 - 0.5, -v), str(v), pos="left", size="scriptsize", color="muted")
        top = -min(vs[0], vs[4])
        c.segment((x0 - 0.4, top), (x0 + 4.4, top), color="series2", width=0.9, dash="dashed")
        for i, v in enumerate(vs):
            end = i in (0, 4)
            c.segment((x0 + i, -2.6), (x0 + i, -v), color="accent" if end else "muted", width=1.1)
            c.point((x0 + i, -v), color="accent" if end else "ink", r=2.4)
            power = ("", "x", "x^2", "x^3", "x^4")[i]
            coefficient = str(cs[i]) if cs[i] != 1 or not power else ""
            c.label((x0 + i, -2.7), coefficient + power, pos="below", size="footnotesize")
        c.segment((x0 - 0.4, -2.6), (x0 + 4.4, -2.6), color="ink", width=0.5)
    c.text((-0.55, 0.62), "order", pos="center", size="scriptsize", color="muted")
    c.text((6.05, 0.62), "order", pos="center", size="scriptsize", color="muted")
