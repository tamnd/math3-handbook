"""F8 Chapter 6, fig:rcfm-closure. An ordered field K with two real closures R and R' and the isomorphism phi.

The roots of x^3 - 3x + 1 serve as the example: in each real closure of Q they are r_1 < r_2 < r_3, and phi maps
the j-th root to the j-th root. The program checks that the cubic has three roots in the order shown.
"""

from mhb.figlib import FULL, figure

ROOTS = sorted((-1.8793852415718, 0.3472963553339, 1.5320888862380))
assert all(abs(r ** 3 - 3 * r + 1) < 1e-9 for r in ROOTS) and ROOTS[0] < ROOTS[1] < ROOTS[2]

ALT = ("A diagram. At the bottom is a box K. Above it on the left is a box R and on the right a box R prime, each "
       "joined to K by a line marked algebraic. An arrow phi goes from R to R prime. Above R stands r1 < r2 < r3, "
       "above R prime stands r1' < r2' < r3', and a dashed arrow between them is marked r j goes to r j prime.")


@figure("f8-rcfm-closure", size=(FULL * 0.72, 2.0), alt=ALT)
def closure(c):
    boxes = {"K": (0, 0), "R": (-2.2, 1.6), "R'": (2.2, 1.6)}
    for name, (x, y) in boxes.items():
        c.rounded_rect(x - 0.45, y - 0.3, x + 0.45, y + 0.3, 0.12, color="ink", width=0.6)
        c.label((x, y), name, pos="center")
    c.segment((-0.4, 0.3), (-1.8, 1.3), color="muted", width=0.6)
    c.segment((0.4, 0.3), (1.8, 1.3), color="muted", width=0.6)
    c.text((-1.15, 0.75), "algebraic", pos="left", size="footnotesize", gap=4)
    c.text((1.15, 0.75), "algebraic", pos="right", size="footnotesize", gap=4)
    c.arrow((-1.65, 1.6), (1.65, 1.6), color="accent", label=r"\varphi", at=0.5, pos="below")
    c.label((-2.2, 2.45), "r_1 < r_2 < r_3", pos="center", size="footnotesize")
    c.label((2.2, 2.45), "r_1' < r_2' < r_3'", pos="center", size="footnotesize")
    c.arrow((-1.05, 2.45), (1.05, 2.45), color="accent", width=0.5, dash="dashed", label=r"r_j \mapsto r_j'",
            at=0.5, pos="above")
