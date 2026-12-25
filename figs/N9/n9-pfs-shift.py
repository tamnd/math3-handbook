"""N9, Chapter 11, fig:pfs-shift. The lines Re s = lambda for d^2/dx^2 + 1 with eta = 1, the zeros +-i and the weights.

The program computes the weights from the products over lambda_j - lambda_i (lem:pfs-weights) and checks their moments
0, 0, 1 and that no zero of s^2 + 1 lies on the lines for lambda = 1, 2, 3.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

LINES = (1, 2, 3)


def weight(j):
    p = F(1)
    for i in LINES:
        if i != j:
            p /= j - i
    return p


W = [weight(j) for j in LINES]
assert W == [F(1, 2), -1, F(1, 2)]
assert [sum(w * j ** k for w, j in zip(W, LINES)) for k in range(3)] == [0, 0, 1]
assert (1j) ** 2 + 1 == 0 and all(complex(0, y).real not in LINES for y in (1, -1))

ALT = ("The complex plane with the real part from 0 to 3.4. Two crosses lie on the vertical axis at i and -i. The axis "
       "is dashed. Three vertical lines with arrows upward stand at 1, 2 and 3 and carry the numbers 1/2, -1 and 1/2 "
       "above their tips.")


@figure("n9-pfs-shift", size=(FULL * 0.75, 2.3), alt=ALT)
def draw(c):
    c.arrow((-0.7, 0), (3.7, 0), color="ink", width=0.5)
    c.label((3.7, 0), r"\operatorname{Re} s", pos="right", size="footnotesize")
    c.arrow((0, -1.6), (0, 1.6), color="muted", width=1.2, dash="dashed")
    c.label((0, 1.6), r"\lambda = 0", pos="above", size="footnotesize", color="muted")
    for y, name in ((1, "i"), (-1, "-i")):
        for s in (1, -1):
            c.path([(-0.08, y - 0.08 * s), (0.08, y + 0.08 * s)], color="series2", width=1.4)
        c.label((0, y), name, pos="left", size="footnotesize", color="series2", gap=5)
    for j, name in zip(LINES, (r"\frac12", "-1", r"\frac12")):
        c.arrow((j, -1.6), (j, 1.6), color="series1", width=1.2)
        c.label((j, 1.6), name, pos="above", size="footnotesize", color="series1")
        c.label((j, 0), str(j), pos="below right", size="footnotesize")
