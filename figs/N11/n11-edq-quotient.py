"""N11, Chapter 4, fig:edq-quotient. Difference quotients of |x| and of a step, for the steps 0.4, 0.2 and 0.1.

The program checks the formulas for the quotients against the definition, and the area 1 of each rectangle.
"""

from mhb.figlib import FULL, figure

HS = [(0.4, "muted", "dashed"), (0.2, "ink", "solid"), (0.1, "accent", "solid")]


def step(x):
    return 1.0 if x > 0 else 0.0


def quotient(u, x, h):
    return (u(x + h) - u(x)) / h


for H, _, _ in HS:
    for k in range(-60, 60):
        X = (k + 0.5) / 100
        assert abs(quotient(abs, X, H) - max(-1, min(1, 1 + 2 * X / H))) < 1e-9
        assert abs(quotient(step, X, H) - (1 / H if -H < X < 0 else 0)) < 1e-9
    assert abs(H * (1 / H) - 1) < 1e-12

ALT = ("Two panels over x from -0.6 to 0.6. (a) Three curves are -1 on the left and 1 on the right, and rise along a"
       " straight segment that ends at x = 0 and starts at -0.4, -0.2 and -0.1. (b) Three rectangles end at x = 0. "
       "They have the widths 0.4, 0.2 and 0.1 and the heights 2.5, 5 and 10.")


@figure("n11-edq-quotient", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    one.axes(-0.6, 0.6, -1.3, 1.15, xlabel="x", ylabel="D^h u", xticks=[-0.4, 0, 0.4], yticks=[-1, 0, 1],
             origin=(-0.6, -1.3), over=0.1)
    for h, color, dash in HS:
        one.path([(-0.6, -1), (-h, -1), (0, 1), (0.6, 1)], color=color, width=1.2, dash=dash)
    one.segment((-0.6, 0), (0.6, 0), color="muted", width=0.5, dash="dotted")
    one.label((-0.31, 0.45), "h = 0.4", pos="center", size="footnotesize", halo=True)
    two.axes(-0.6, 0.6, 0, 10.5, xlabel="x", ylabel="D^h s", xticks=[-0.4, -0.2, 0, 0.4], yticks=[],
             origin=(-0.6, 0), over=0.4)
    for h, color, dash in HS:
        two.path([(-0.6, 0), (-h, 0), (-h, 1 / h), (0, 1 / h), (0, 0), (0.6, 0)], color=color, width=1.2, dash=dash)
        two.label((0, 1 / h), f"{1 / h:g}", pos="right", size="footnotesize", gap=3)
