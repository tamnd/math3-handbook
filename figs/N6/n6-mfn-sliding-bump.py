"""N6, Chapter 4, fig:mfn-sliding-bump. Bumps that slide to infinity.

f_n is the indicator of [n, n + 1] on the real line, drawn for n = 0, ..., 4 in the five series colours. Each bump
has height 1 and width 1. At a fixed x, f_n(x) = 0 once n > x, so f_n -> 0 at every point, but sup f_n = 1 for every
n, so the convergence is uniform off no set of finite measure.

The program checks that f_n(x) = 0 for n > x on a grid, and that two bumps share at most one point.
"""

from mhb.figlib import FULL, figure


def bump(n, x):
    return 1.0 if n <= x <= n + 1 else 0.0


for i in range(0, 600):
    x = i / 100
    assert all(bump(n, x) == 0 for n in range(5) if n > x)
assert sum(bump(1, i / 1000) * bump(2, i / 1000) for i in range(6001)) == 1

COLOURS = ["series1", "series2", "series3", "series4", "series5"]
DASH = ["solid", "dashed", "solid", "dashed", "solid"]

ALT = ("Five rectangular bumps of height 1 on the real line, over the intervals from 0 to 1, 1 to 2, 2 to 3, 3 to 4 "
       "and 4 to 5, in five colours and labelled f_0 to f_4. An arrow above them points to the right.")


@figure("n6-mfn-sliding-bump", size=(FULL * 0.85, 1.6), aspect="auto", alt=ALT)
def sliding_bump(p):
    p.axes(-0.3, 5.6, 0, 1.4, xlabel="x", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[1], over=0.2)
    for n in range(5):
        p.path([(n, 0), (n, 1), (n + 1, 1), (n + 1, 0)], color=COLOURS[n], width=1.2, dash=DASH[n])
        p.label((n + 0.5, 1), f"f_{n}", pos="below", size="footnotesize", color=COLOURS[n])
    p.arrow((1.5, 1.3), (4.5, 1.3), color="muted", width=0.5)
