"""S24, Chapter 9, fig:sec-exp-slopes (04-sec-exp-sin.md).

The secant slopes (b^h - 1)/h of y = b^x at (0, 1) against the step h, for b = 2, e and 3. Each curve has a hole at
h = 0, at the height ln b: 0.693, 1 and 1.099.
"""
import math

from mhb.figlib import WIDE, figure

BASES = ((2.0, "b = 2", "muted"), (math.e, "b = e", "accent"), (3.0, "b = 3", "ink"))


def m(b, h):
    return (b ** h - 1) / h


for b, _, _ in BASES:
    assert abs(m(b, 1e-6) - math.log(b)) < 1e-5
    assert m(b, -0.5) < math.log(b) < m(b, 0.5)
assert abs(m(2, 0.1) - 0.7177) < 1e-4 and abs(m(2, -0.1) - 0.6697) < 1e-4

ALT = ("Axes with the step h from -1 to 1 and the slope from 0 to 2. Three rising curves: the lowest for the base 2 "
       "passes the height 0.693 at h = 0, the middle one for the base e passes the height 1, and the highest for the "
       "base 3 passes 1.099. Each curve has a hollow circle at h = 0.")


@figure("s24-sec-exp-slopes", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def exp_slopes(c):
    c.axes(-1.1, 1.1, 0, 2.2, xlabel="h", ylabel="m", xticks=[-1, -0.5, 0.5, 1], yticks=[0.5, 1.5, 2])
    for b, name, col in BASES:
        c.function(lambda h, b=b: m(b, h), -1.0, -1e-3, color=col)
        c.function(lambda h, b=b: m(b, h), 1e-3, 1.0, color=col)
        c.point((0, math.log(b)), color=col, hollow=True, r=1.8)
        c.text((1.0, m(b, 1.0)), name, pos="right", size="footnotesize", color=col)
    c.label((0, math.log(2)), "0.693", pos="below right", size="footnotesize", color="muted")
    c.label((0, math.log(3)), "1.099", pos="above left", size="footnotesize")
