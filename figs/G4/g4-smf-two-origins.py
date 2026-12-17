"""G4, Chapter 1, fig:smf-two-origins.

The line with two origins: two copies of the real line with each point x other than 0 in one copy glued to x in the
other. It is drawn as one line with the origin doubled, the two origins 0_1 and 0_2 above and below the gap. The
points 1/n, n = 1, ..., 8, are marked; they converge to both origins, since each neighbourhood of 0_1 and each
neighbourhood of 0_2 contains all of them from some n on. Two charts are shown as brackets.

The program checks that the open intervals (-e, e) around 0_1 and 0_2, minus the origins, always meet in the points
1/n with n > 1/e, so that no two neighbourhoods of the origins are disjoint.
"""

import numpy as np

from mhb.figlib import FULL, figure

for e in np.linspace(0.01, 1.0, 100):
    common = [1 / n for n in range(1, 200) if 1 / n < e]
    assert common, e

ALT = ("A horizontal line with a gap at the middle. Just above the gap is a dot labelled 0 1 and just below it a dot "
       "labelled 0 2. Dots at 1, one half, one third and so on crowd toward the gap from the right. Two brackets "
       "above and below show the two charts, each the whole line with one of the two origins.")


@figure("g4-smf-two-origins", size=(FULL, 1.3), alt=ALT)
def two_origins(ax):
    ax.segment((-3.2, 0), (-0.06, 0), color="ink", width=0.9)
    ax.segment((0.06, 0), (3.2, 0), color="ink", width=0.9)
    ax.arrow((3.0, 0), (3.3, 0), color="ink", width=0.9)
    ax.arrow((-3.0, 0), (-3.3, 0), color="ink", width=0.9)
    ax.point((0, 0.28), r"0_1", pos="above", color="series1")
    ax.point((0, -0.28), r"0_2", pos="below", color="series3")
    ax.segment((-0.06, 0), (0, 0.28), color="series1", width=0.5)
    ax.segment((0.06, 0), (0, 0.28), color="series1", width=0.5)
    ax.segment((-0.06, 0), (0, -0.28), color="series3", width=0.5)
    ax.segment((0.06, 0), (0, -0.28), color="series3", width=0.5)
    for n in range(1, 9):
        ax.point((2.4 / n, 0), r=1.3, color="series2")
    ax.label((2.4, 0), "1", pos="below", size="footnotesize")
    ax.label((1.2, 0), r"\tfrac12", pos="below", size="footnotesize")
    ax.label((0.8, 0), r"\tfrac13", pos="below", size="footnotesize")
    ax.brace((-3.0, 0.75), (3.0, 0.75), r"U_1 = \mathbb{R}\setminus\{0\}\cup\{0_1\}", amplitude=3)
    ax.brace((3.0, -0.75), (-3.0, -0.75), r"U_2 = \mathbb{R}\setminus\{0\}\cup\{0_2\}", amplitude=3)
    ax.view(-3.5, 3.5, -1.5, 1.5)
