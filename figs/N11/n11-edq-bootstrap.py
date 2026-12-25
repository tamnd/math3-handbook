"""N11, Chapter 4, fig:edq-bootstrap. The induction for higher regularity as steps between Sobolev spaces.

In (a) the datum f in H^k lifts u from H^(k+1) to H^(k+2). In (b) the right side is a multiple of u.
"""

from mhb.figlib import FULL, figure

STEPS = [(k, k + 2) for k in range(4)]
ZIGZAG = [(1, 3), (3, 5)]
assert all(b - a == 2 for a, b in STEPS + ZIGZAG) and all(q[0] == p[1] for p, q in zip(ZIGZAG, ZIGZAG[1:]))

ALT = ("Two panels with two columns of Sobolev spaces, the right side on the left and the solution on the right. "
       "(a) Arrows go from H^k in the left column to H^(k+2) in the right column for k = 0, 1, 2, 3, and arrows in "
       "the right column go up by one space each. (b) A zigzag goes from H^1 of the solution across to H^1 of the "
       "right side, up to H^3 of the solution, across, up to H^5, and on.")


def name(k):
    return "L^2" if k == 0 else f"H^{k}"


@figure("n11-edq-bootstrap", size=(FULL * 0.95, 2.5), panels=2, aspect="auto", alt=ALT)
def draw(one, two):
    for c in (one, two):
        c.view(-0.4, 2.4, -0.5, 6.6)
    for k in range(4):
        one.label((0, k), name(k), pos="center", size="footnotesize")
    for k in range(1, 6):
        one.label((2, k), name(k), pos="center", size="footnotesize")
    for a, b in STEPS:
        one.arrow((0.25, a + 0.12), (1.75, b - 0.12), color="accent", width=1.1)
        one.arrow((2, b - 1 + 0.32), (2, b - 0.32), color="muted", width=0.9)
    one.label((0, 6), "f", pos="center")
    one.label((2, 6), "u", pos="center")
    for k in range(1, 6):
        color = "ink" if k % 2 else "muted"
        two.label((0, k), name(k), pos="center", size="footnotesize", color=color)
        two.label((2, k), name(k), pos="center", size="footnotesize", color=color)
    for a, b in ZIGZAG:
        two.arrow((1.75, a), (0.25, a), color="muted", width=0.9)
        two.arrow((0.25, a + 0.12), (1.75, b - 0.12), color="accent", width=1.1)
    two.arrow((1.75, 5), (0.25, 5), color="muted", width=0.9)
    two.label((0, 6), r"\lambda u", pos="center")
    two.label((2, 6), "u", pos="center")
