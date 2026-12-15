"""S18, Chapter 5, fig:cmpd-steps (02-cmpd-periods.md).

1000 at 12 % for 24 months, added yearly, quarterly and monthly. One unit of height stands for 25 above 1000.
"""
from mhb.figlib import FULL, figure

U = 25


def stairs(n):
    """Amount after each month when the interest is added every 12/n months for 2 years."""
    step, f = 12 // n, 1 + 0.12 / n
    return [1000 * f ** (m // step) for m in range(25)]


Y, Q, M = stairs(1), stairs(4), stairs(12)
assert round(Y[24], 2) == 1254.40 and round(Q[24], 2) == 1266.77 and round(M[24], 2) == 1269.73


def path(v):
    pts = [(0, 0)]
    for m in range(1, 25):
        pts += [(m, (v[m - 1] - 1000) / U), (m, (v[m] - 1000) / U)]
    return pts


@figure("s18-cmpd-steps", size=(FULL * 0.9, 2.7), alt="Three staircases over 24 months, all starting at 1000. The yearly one has 2 tall steps and ends at 1254.40. The quarterly one has 8 steps and ends at 1266.77. The monthly one has 24 small steps and ends at 1269.73, the highest.")
def steps(c):
    c.axes(0, 25, 0, 11.5, xlabel=r"\text{month}", ylabel="", xticks=[6, 12, 18, 24], yticks=[0, 2, 4, 6, 8, 10],
           yticklabels=["1000", "1050", "1100", "1150", "1200", "1250"], zero="")
    for v, col, name, pos in [(Y, "muted", "1254.40", "below right"), (Q, "series2", "1266.77", "right"),
                              (M, "series1", "1269.73", "above right")]:
        c.path(path(v), color=col)
        c.label((24, (v[24] - 1000) / U), name, pos=pos, size="footnotesize", color=col)
    c.label((12, (Y[12] - 1000) / U), r"\text{yearly}", pos="above left", color="muted", size="footnotesize")
    c.label((6, (M[6] - 1000) / U), r"\text{monthly}", pos="above left", color="series1", size="footnotesize")
