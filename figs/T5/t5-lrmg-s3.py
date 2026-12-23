"""T5, Chapter 7, fig:lrmg-s3. The subfields of the splitting field of x^3 - 3 over Q_3 with the breaks of the steps.

The program computes the breaks of the steps from the numbers i_G:
1 for the elements of order 2 and 4 for those of order 3.
"""

from mhb.figlib import FULL, figure

FLIPS, TURNS = [1, 1, 1], [4, 4]
assert {i - 1 for i in TURNS} == {3}                    # M over Q_3(zeta_3), the subgroup A_3
assert sum(FLIPS) / 3 - 1 == 0                          # Q_3(zeta_3) over Q_3, the quotient by A_3
assert {i - 1 for i in FLIPS[:1]} == {0}                # M over a cubic field, a subgroup of order 2

ALT = ("A diamond of fields. At the bottom Q_3, on the left Q_3(zeta_3), on the right the cubic field Q_3 with the "
       "cube root of 3, at the top M. The step from Q_3 to Q_3(zeta_3) has the degree 2 and the break 0. The step from "
       "there to M has the degree 3 and the break 3. The step from Q_3 to the cubic field has the degree 3 and is "
       "not Galois. The step from there to M has the degree 2 and the break 0.")


@figure("t5-lrmg-s3", size=(FULL, 2.6), aspect="auto", alt=ALT)
def plot(c):
    c.view(-7.0, 7.0, -0.5, 6.5)
    bottom, left, right, top = (0, 0), (-3.4, 3), (3.4, 3), (0, 6)
    for p, name in ((bottom, r"\mathbb{Q}_3"), (left, r"\mathbb{Q}_3(\zeta_3)"),
                    (right, r"\mathbb{Q}_3(\sqrt[3]{3})"), (top, "M")):
        c.label(p, name, pos="center", size="small", gap=0)

    def step(p, q, color, side, first, second):
        a = (p[0] + 0.2 * (q[0] - p[0]), p[1] + 0.2 * (q[1] - p[1]))
        b = (p[0] + 0.8 * (q[0] - p[0]), p[1] + 0.8 * (q[1] - p[1]))
        c.segment(a, b, color=color, width=1.1)
        x, y = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        c.text((x + (0.45 if side == "right" else -0.45), y + 0.27), first, pos=side, size="footnotesize", gap=0)
        c.text((x + (0.45 if side == "right" else -0.45), y - 0.27), second, pos=side, size="footnotesize",
               color="muted", gap=0)

    step(bottom, left, "ink", "left", "break $0$", "tame, degree $2$")
    step(left, top, "accent", "left", "break $3$", "wild, degree $3$")
    step(bottom, right, "muted", "right", "not Galois", "degree $3$")
    step(right, top, "ink", "right", "break $0$", "tame, degree $2$")
