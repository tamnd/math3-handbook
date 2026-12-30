"""F10, Chapter 6, fig:intl-or. The disjunction "f < 1 or f > 0" for f(t) = t holds on a cover of the line.

The two open sets are (-inf, 1), where f is below 1, and (0, inf), where f is above 0. The program samples the line
from -3 to 3, checks that each sample lies in one of the two sets, and checks that neither condition holds at all
samples, so that neither part of the disjunction holds on the whole line.
"""

import numpy as np

from mhb.figlib import FULL, figure

T = np.linspace(-3, 3, 601)
BELOW = T < 1
ABOVE = T > 0
assert np.all(BELOW | ABOVE)
assert not np.all(BELOW) and not np.all(ABOVE)
assert np.any(BELOW & ABOVE)

ALT = ("Axes with the line f(t) = t and a dashed horizontal line at height 1. Below the axes, two thick "
       "bars: the first runs from the left edge to an open end at 1 and is labeled f below 1, the second runs "
       "from an open end at 0 to the right edge and is labeled f above 0. The bars overlap between 0 and 1.")


@figure("f10-intl-or", size=(FULL * 0.85, 2.3), alt=ALT)
def or_fig(c):
    c.view(-3.4, 3.9, -2.9, 2.6)
    c.axes(-3.0, 3.0, -1.2, 2.0, xlabel="t", ylabel="", xticks=(-2, -1, 1, 2), yticks=(1,), zero="")
    c.curve(np.array([(-1.2, -1.2), (2.0, 2.0)]))
    c.label((2.0, 2.0), "f", pos="right", color="accent")
    c.segment((0.25, 1.0), (3.0, 1.0), color="muted", dash="dashed", width=0.5)
    c.segment((-3.4, -1.75), (1.0, -1.75), color="accent", width=2.2)
    c.point((1.0, -1.75), color="accent", hollow=True)
    c.label((-1.4, -1.75), "f < 1", pos="below", size="footnotesize")
    c.segment((0.0, -2.35), (3.9, -2.35), color="ink", width=2.2)
    c.point((0.0, -2.35), color="ink", hollow=True)
    c.label((2.4, -2.35), "f > 0", pos="below", size="footnotesize")
    c.helper((0.0, -2.35), (0.0, -1.2))
    c.helper((1.0, -1.75), (1.0, -0.5))
    c.helper((1.0, 0.05), (1.0, 1.0))
