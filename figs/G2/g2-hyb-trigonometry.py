"""G2, Chapter 10, fig:hyb-trigonometry. The angle sum of an equilateral triangle.

An equilateral hyperbolic triangle with side s has three equal angles alpha with cos alpha = cosh s/(1 + cosh s),
by the law of cosines. The curve is the angle sum 3 alpha as a function of s. The program checks the formula against
the law of cosines and checks that the sum falls from pi toward 0.
"""

import numpy as np

from mhb.figlib import figure


def angle(s):
    return np.arccos(np.cosh(s) / (1 + np.cosh(s)))


S = np.linspace(0.0, 6.0, 241)
for s in (0.3, 1.0, 2.5):
    # law of cosines: cosh s = cosh^2 s - sinh^2 s cos(alpha)
    assert abs(np.cosh(s) - (np.cosh(s) ** 2 - np.sinh(s) ** 2 * np.cos(angle(s)))) < 1e-12
SUM = 3 * angle(S)
assert abs(SUM[0] - np.pi) < 1e-12 and np.all(np.diff(SUM) < 0)

ALT = ("A graph with the side s of an equilateral triangle across, from 0 to 6, and its angle sum up. A dashed "
       "horizontal line marks pi, the Euclidean sum. The curve starts at pi for s = 0 and falls toward 0. The gap "
       "between the dashed line and the curve is the angle defect.")


@figure("g2-hyb-trigonometry", size=(3.4, 2.0), aspect="auto", alt=ALT)
def trigonometry(c):
    c.axes(0, 6.3, 0, 3.5, xlabel="s", ylabel=r"3\alpha")
    c.segment((0, np.pi), (6.0, np.pi), color="muted", width=0.6, dash="dashed")
    c.label((6.0, np.pi), r"\pi", pos="above")
    c.curve([(s, v) for s, v in zip(S, SUM)], color="accent", width=1.2)
    s0 = 2.0
    c.helper((s0, 3 * angle(s0)), (s0, np.pi))
    c.label((s0, (3 * angle(s0) + np.pi) / 2), "defect", pos="right", math=False)
