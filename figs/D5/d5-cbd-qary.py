"""D5, Chapter 4, fig:cbd-qary. The Gilbert-Varshamov curves for q = 2, 4, 16, 256 and the Singleton line.

The curve is 1 - h_q(delta) for 0 < delta < 1 - 1/q. The program checks that the curves rise with q at each delta, that
all lie below 1 - delta, and that the gap to 1 - delta is at most 1/log_2 q, the bound of Section 4.6.
"""

from math import log

from mhb.figlib import FULL, figure

QS = (2, 4, 16, 256)


def h(q, x):
    if x <= 0:
        return 0.0
    return (x * log(q - 1) - x * log(x) - ((1 - x) * log(1 - x) if x < 1 else 0)) / log(q)


CURVES = {q: [(k / 1000 * (1 - 1 / q), 1 - h(q, k / 1000 * (1 - 1 / q))) for k in range(1001)] for q in QS}
for q in QS:
    for d, r in CURVES[q][1:-1]:
        assert r < 1 - d and 1 - d - r <= log(2) / log(q)
for a, b in zip(QS, QS[1:]):
    assert all(1 - h(a, d) < 1 - h(b, d) for d, _ in CURVES[a][1:-1])
assert abs(1 - h(256, 0.5) - 0.3753) < 1e-3

ALT = ("The unit square with the relative distance across and the rate upward. A dashed straight line falls from (0, 1) "
       "to (1, 0), the Singleton line. Below it, four curves fall from (0, 1) to height 0, for q = 2 at 0.5, q = 4 at "
       "0.75, q = 16 at 0.9375 and q = 256 near 1. The larger q is, the nearer the curve is to the line.")


@figure("d5-cbd-qary", size=(FULL, 2.9), aspect="auto", alt=ALT)
def qary(c):
    c.axes(0, 1.03, 0, 1.05, xlabel=r"\delta", ylabel="R", xticks=[0, 0.25, 0.5, 0.75, 1],
           xticklabels=["0", "0.25", "0.5", "0.75", "1"], yticks=[0, 0.25, 0.5, 0.75, 1],
           yticklabels=["0", "0.25", "0.5", "0.75", "1"], over=0.04)
    c.segment((0, 1), (1, 0), color="muted", dash="dashed", width=0.9)
    for k, q in enumerate(QS):
        c.curve(CURVES[q], color=f"series{k + 1}", width=1.1)
        y = 0.70 - 0.085 * k
        c.segment((0.66, y), (0.72, y), color=f"series{k + 1}", width=1.1)
        c.label((0.73, y), f"q = {q}", pos="right", size="footnotesize")
    c.segment((0.66, 0.785), (0.72, 0.785), color="muted", dash="dashed", width=0.9)
    c.text((0.73, 0.785), "Singleton line", pos="right", size="footnotesize")
