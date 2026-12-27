"""P6, Chapter 6, fig:wsol-gluing. Two weak solutions put on one space in the proof of thm:wsol-yamada-watanabe.

Two boxes on the left for the two solutions on their own spaces, two boxes in the middle for the regular conditional
laws of X^1 and X^2 given the Brownian path, and one box on the right for the product space with the law
W(dw) Q^1(w, dx) Q^2(w, dy). The program checks that the boxes of a row do not overlap.
"""

from mhb.figlib import FULL, figure

from _wsol import box

H = 1.6
BOXES = {
    "one": (2.2, 4.0, 4.0, ["$(X^1, B^1)$ on $\\Omega_1$"]),
    "two": (2.2, 1.0, 4.0, ["$(X^2, B^2)$ on $\\Omega_2$"]),
    "q1": (7.1, 4.0, 4.4, ["law of $X^1$ given", "$B^1 = w$: $Q^1(w, dx)$"]),
    "q2": (7.1, 1.0, 4.4, ["law of $X^2$ given", "$B^2 = w$: $Q^2(w, dy)$"]),
    "glue": (12.3, 2.5, 4.4, ["on $C \\times C \\times C$:", "$W(dw) \\, Q^1(w, dx) \\, Q^2(w, dy)$"]),
}
for a, b in (("one", "q1"), ("two", "q2"), ("q1", "glue")):
    (xa, _, wa, _), (xb, _, wb, _) = BOXES[a][:4], BOXES[b][:4]
    assert xb - wb / 2 - (xa + wa / 2) >= 0.5

ALT = ("A diagram of five boxes. On the left, two boxes: the pair X1, B1 on the space Omega1 and the pair X2, B2 on "
       "the space Omega2. Arrows lead to two boxes in the middle: the law Q1 of X1 given B1 = w and the law Q2 of X2 "
       "given B2 = w. Arrows from both lead to one box on the right: the measure W(dw) Q1(w, dx) Q2(w, dy) on the "
       "product of three path spaces.")


@figure("p6-wsol-gluing", size=(FULL, 1.8), alt=ALT)
def gluing(c):
    c.view(-0.1, 14.6, -0.1, 5.1)
    for key, (x, y, w, lines) in BOXES.items():
        box(c, x, y, w, H, lines, color="accent" if key == "glue" else "ink", width=0.9 if key == "glue" else 0.6)
    for a, b in (("one", "q1"), ("two", "q2")):
        (xa, ya, wa, _), (xb, _, wb, _) = BOXES[a], BOXES[b]
        c.arrow((xa + wa / 2, ya), (xb - wb / 2, ya), width=0.6)
    xg, yg, wg, _ = BOXES["glue"]
    for a in ("q1", "q2"):
        xa, ya, wa, _ = BOXES[a]
        c.arrow((xa + wa / 2, ya), (xg - wg / 2, yg + (0.4 if ya > yg else -0.4)), width=0.6)
