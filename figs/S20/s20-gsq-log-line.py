"""S20, Chapter 4, fig:gsq-log-line (02-gsq-nth-term.md).

The points (n, log a_n) for a_n = 3 * 2^(n-1), n = 1 to 20, with the common logarithm. They lie on the line
y = log 3 + (x - 1) log 2 (dashed). The dashed level y = 6 is crossed between n = 19 and n = 20.
"""
import math

from mhb.figlib import FULL, figure

L2, L3 = math.log10(2), math.log10(3)
PTS = [(n, math.log10(3 * 2 ** (n - 1))) for n in range(1, 21)]
assert all(abs(y - (L3 + (n - 1) * L2)) < 1e-12 for n, y in PTS)
assert PTS[18][1] < 6 < PTS[19][1]


@figure("s20-gsq-log-line", size=(FULL * 0.8, 2.3), aspect="auto", alt="Axes with n from 0 to 20 and log a n from 0 to 7. Twenty dots rise along a dashed straight line from about 0.48 at n equal to 1 to about 6.2 at n equal to 20. A horizontal dashed line at height 6 is crossed between n equal to 19 and 20.")
def log_line(c):
    c.axes(0, 20.5, 0, 7, xlabel="n", ylabel="\\log a_n", xticks=[5, 10, 15, 20], yticks=[1, 2, 3, 4, 5, 6])
    c.function(lambda x: L3 + (x - 1) * L2, 0.5, 20.5, color="muted", dash="dashed", width=0.8)
    c.path([(0, 6), (20.5, 6)], color="ink", dash="dotted", width=0.6)
    c.label((2, 6), "\\text{level } 10^6", pos="above", size="footnotesize")
    for p in PTS:
        c.point(p, color="accent", r=2.0)
    c.label((10, L3 + 9 * L2), "\\text{slope } \\log 2", pos="below right", size="footnotesize", color="muted")
