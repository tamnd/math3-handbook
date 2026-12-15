"""N3, Chapter 7, fig:nsp-moving-bump.

The moving bump: b is the tent of height 1 on [0, 1], and f_n(x) = b(x - n) on the line. At each fixed x the values
f_n(x) are 0 once n > x, so f_n -> 0 pointwise. But each f_n has the value 1 at n + 1/2, so the uniform distance
from f_n to 0 is 1 for every n.

The method: the program checks both facts at the point x = 2.3 and at the peaks.
"""

from mhb.figlib import FULL, figure


def b(x):
    return max(0.0, 1 - abs(2 * x - 1))


def fn(n):
    return lambda x: b(x - n)


assert all(fn(n)(2.3) == 0 for n in range(3, 50))
assert all(fn(n)(n + 0.5) == 1 for n in range(50))
COLS = ("series1", "series2", "series3", "series4")
ALT = ("Axes with x from 0 to 5. Four triangular tents of height 1 sit side by side on the x-axis, on the intervals "
       "from 0 to 1, 1 to 2, 2 to 3 and 3 to 4, labelled f_0 to f_3. A dotted vertical line marks a fixed point x, "
       "and an arrow to the right shows the tents moving away.")


@figure("n3-nsp-moving-bump", size=(FULL * 0.8, 1.5), alt=ALT)
def bumps(c):
    c.view(-0.3, 5.6, -0.35, 1.35)
    c.axes(0, 5.2, 0, 1.05, xticks=(1, 2, 3, 4, 5), yticks=(1,), over=0.15)
    for n, col in enumerate(COLS):
        dash = "solid" if n < 3 else "dashed"
        c.path([(n, 0), (n + 0.5, 1), (n + 1, 0)], color=col, width=1.0, dash=dash)
        c.label((n + 0.5, 1), f"f_{n}", pos="above", size="scriptsize", color=col)
    c.segment((2.3, 0), (2.3, 1.05), color="muted", width=0.5, dash="dotted")
    c.arrow((4.3, 0.6), (5.2, 0.6), color="muted")
