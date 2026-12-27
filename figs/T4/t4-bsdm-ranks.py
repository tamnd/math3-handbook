"""T4, Chapter 12, fig:bsdm-ranks.

A histogram of the analytic ranks of 192 isogeny classes of conductor below 1000. They come from the search of
Survey in examples/T4/lseries over the equations [a1, a2, a3, a4, a6] with a1, a3 in {0, 1}, a2 in {-1, 0, 1},
|a4|, |a6| <= 100 and discriminant prime to 6. There are 75 classes of rank 0, 106 of rank 1 and 11 of rank 2.

The method: the counts and the rank-2 conductors are those that TestSurvey in examples/T4/lseries checks. The script
checks that the counts add up to 192 and that the 11 rank-2 conductors are below 1000, start at 389 (the smallest
conductor of rank 2) and are in order.
"""

from mhb.figlib import FULL, figure

COUNTS = {0: 75, 1: 106, 2: 11}
RANK2 = [389, 433, 563, 571, 643, 655, 707, 709, 817, 997, 997]
assert sum(COUNTS.values()) == 192
assert len(RANK2) == COUNTS[2] and RANK2 == sorted(RANK2) and RANK2[0] == 389 and RANK2[-1] < 1000

ALT = ("A bar chart of the analytic ranks of 192 isogeny classes of conductor below 1000. The bar for rank 0 has "
       "height 75, the bar for rank 1 has height 106 and the bar for rank 2 has height 11. A note over the rank 2 "
       "bar says that its conductors run from 389 to 997.")


@figure("t4-bsdm-ranks", size=(FULL * 0.8, 2.4), aspect="auto", alt=ALT)
def ranks(c):
    c.view(-0.9, 3.2, -18, 128)
    c.axes(-0.6, 2.8, 0, 120, xlabel=r"r_{\mathrm{an}}", ylabel="", xticks=[], yticks=[0, 25, 50, 75, 100],
           origin=(-0.6, 0))
    c.text((-0.45, 121), "classes", pos="right", size="footnotesize")
    w = 0.32
    for r, n in COUNTS.items():
        c.region([(r - w, 0), (r + w, 0), (r + w, n), (r - w, n)], color="series1", k=0.55, edge="series1",
                 width=0.6)
        c.label((r, n), str(n), pos="above")
        c.label((r, 0), str(r), pos="below")
    c.text((2, 36), "conductors", pos="center", size="scriptsize", color="muted")
    c.text((2, 28), "389 to 997", pos="center", size="scriptsize", color="muted")
