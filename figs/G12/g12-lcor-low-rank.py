"""G12, Chapter 4, fig:lcor-low-rank.

The six coverings in low dimension, with the dimensions and the fundamental group of the group on the left.

The program checks that the two groups of a row have the same dimension, from the formulas for the classical groups.
"""

from mhb.figlib import FULL, figure

su, sp, so = (lambda n: n * n - 1), (lambda n: n * (2 * n + 1)), (lambda n: n * (n - 1) // 2)
SLC = 2 * (2 * 2 - 1)     # the real dimension of SL(2, C)
SLR = 2 * 2 - 1
ROWS = [("SU(2)", "SO(3)", su(2), so(3), "1"),
        (r"SU(2) \times SU(2)", "SO(4)", 2 * su(2), so(4), "1"),
        ("Sp(2)", "SO(5)", sp(2), so(5), "1"),
        ("SU(4)", "SO(6)", su(4), so(6), "1"),
        (r"SL(2, \mathbb{C})", "SO(1, 3)_0", SLC, so(4), "1"),
        (r"SL(2, \mathbb{R})", "SO(1, 2)_0", SLR, so(3), r"\mathbb{Z}")]
assert all(r[2] == r[3] for r in ROWS) and [r[2] for r in ROWS] == [3, 6, 10, 15, 6, 3]
ALT = ("Six rows with an arrow from a group on the left to a group on the right: SU(2) to SO(3), SU(2) x SU(2) to SO(4), "
       "Sp(2) to SO(5), SU(4) to SO(6), SL(2, C) to SO(1, 3)_0 and SL(2, R) to SO(1, 2)_0. The dimensions are 3, 6, 10, 15, "
       "6 and 3. The fundamental group of the left group is 1 in the first five rows and Z in the last row.")


@figure("g12-lcor-low-rank", size=(FULL, 2.5), alt=ALT)
def rows(ax):
    ax.text((5.45, 0.8), "dimension", pos="center", size="footnotesize", color="muted")
    ax.label((7.6, 0.8), r"\pi_1", pos="center", size="footnotesize", color="muted")
    ax.path([(-1.1, 0.48), (8.0, 0.48)], color="light", width=0.6)
    for k, (a, b, d, _, pi) in enumerate(ROWS):
        y = -0.62 * k
        last = pi != "1"
        ax.label((0, y), a, pos="center")
        ax.path([(1.25, y), (2.55, y)], color="ink" if last else "accent", width=1.0, arrow="->")
        ax.label((3.4, y), b, pos="center")
        ax.label((5.45, y), str(d), pos="center")
        ax.label((7.6, y), pi, pos="center", color="ink")
