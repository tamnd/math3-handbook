"""G25, Chapter 5, fig:fnpl-timeline. The search for the plane of order 10.

Above the axis: the theorem of Bruck and Ryser, the first searches and the second search of Roy (2011), with the
years of Lam, Thiel and Swiercz (1989) and of Bright et al. (2020, 2021). Below the axis: the searches with
certificates that a computer can check.
"""

from mhb.figlib import FULL, figure

X0, X1 = 1945, 2025
STEP = 0.3
# (year, words, level): each label stands to the right of the top of its stem.
# In the group 1973 to 1989 a stem further right is lower, so that no stem meets a label.
UP = [(1949, "Bruck, Ryser", 1), (1973, "weight 15", 5), (1974, "Carter: weight 16, in part", 4),
      (1983, "weight 12", 3), (1985, "weight 16", 2), (1989, "weight 19", 1), (2011, "Roy: second search", 1)]
GROUP = [e for e in UP if 1970 < e[0] < 1990]
assert all(GROUP[i][2] > GROUP[i + 1][2] for i in range(len(GROUP) - 1))
# (year, words, level): each label stands to the left of its stem, below the axis.
DOWN = [(2020, "hyperovals", 1), (2020, "weight 15", 2), (2020, "weight 16", 3), (2021, "weight 19", 4)]
assert all(X0 < y < X1 for y, _, _ in UP + DOWN)
assert max(h for y, _, h in DOWN if y == 2020) < max(h for y, _, h in DOWN if y == 2021)

ALT = ("A time axis from 1945 to 2025 with ticks every ten years. Above it: 1949 Bruck and Ryser, 1973 weight 15, "
       "1974 Carter with part of weight 16, 1983 weight 12, 1985 weight 16, 1989 weight 19, 2011 the second search of Roy. "
       "Below it: in 2020 the hyperovals, weight 15 and weight 16, and in 2021 weight 19.")

K = 0.1


@figure("g25-fnpl-timeline", size=(FULL * 0.97, 2.6), alt=ALT)
def plot(a):
    a.segment((K * X0, 0), (K * X1, 0), color="ink", width=0.6)
    for y in range(1950, 2030, 10):
        a.tick((K * y, 0), (1, 0), length=4.0)
    for y in range(1950, 2020, 20):
        a.label((K * y, 0), str(y), pos="below", size="footnotesize", gap=2.5, math=False)
    for y, words, h in UP:
        a.segment((K * y, 0), (K * y, STEP * h), color="muted", width=0.5)
        a.point((K * y, 0), r=1.8)
        a.label((K * y, STEP * h), words, pos="right", size="footnotesize", math=False, gap=2.0)
    for y in sorted({y for y, _, _ in DOWN}):
        low = max(h for z, _, h in DOWN if z == y)
        a.segment((K * y, 0), (K * y, -0.2 - STEP * low), color="muted", width=0.5)
        a.point((K * y, 0), r=1.8, color="accent")
    for y, words, h in DOWN:
        a.label((K * y, -0.2 - STEP * h), words, pos="left", size="footnotesize", math=False, gap=2.0,
                color="accent")
