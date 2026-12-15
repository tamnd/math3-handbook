"""S13, Chapter 8, fig:frq-sim. Twenty blocks of three random digits simulate three penalties of Leo: the digits 0 to
6 are a goal and 7 to 9 a miss. The blocks with three goals are shaded."""

from mhb.figlib import FULL, figure
from _s13 import table

BLOCKS = "906 790 377 420 875 135 062 956 644 724 527 379 609 032 348 535 876 719 582 363".split()


@figure("s13-frq-sim", size=(FULL, 1.7), alt="A table of 20 blocks of three digits in four rows of five: 906 790 377 420 875, 135 062 956 644 724, 527 379 609 032 348, 535 876 719 582 363. The seven blocks with no digit 7, 8 or 9 are shaded: 420, 135, 062, 644, 032, 535 and 363.")
def sim(c):
    assert len(BLOCKS) == 20 and all(len(b) == 3 for b in BLOCKS)
    rows = [[BLOCKS[5 * i + j] for j in range(5)] for i in range(4)]
    goals = {(i, j) for i in range(4) for j in range(5) if all(int(d) <= 6 for d in rows[i][j])}
    assert len(goals) == 7
    table(c, rows, at=(0.3, 1.2), cw=0.62, rh=0.3, head=False, shade=goals, size="footnotesize")
    c.text((4.0, 0.9), "0 to 6: goal", pos="right", size="footnotesize")
    c.text((4.0, 0.55), "7 to 9: miss", pos="right", size="footnotesize")
    c.text((4.0, 0.2), "shaded: three goals", pos="right", size="footnotesize")
