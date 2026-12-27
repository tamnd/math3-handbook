"""N23, Chapter 11, fig:melh-ramanujan. The two lines in the proof of Ramanujan's master theorem, for N = 3 and delta = 0.6."""

from mhb.figlib import FULL, figure, tint

DELTA, C, N = 0.6, 0.3, 3
POLES = [k for k in range(-N - 1, 3) if -N - 0.5 < k < C]
assert 0 < C < DELTA < 1 and POLES == [-3, -2, -1, 0]

ALT = ("A plane where the half-plane to the left of 0.6 is shaded. A vertical line with an arrow up is at c between 0 and 0.6. A "
       "second vertical line with an arrow up is at minus 3.5. Crosses at minus 3, minus 2, minus 1 and 0 lie between the lines. "
       "Pale crosses at minus 4, 1 and 2 lie outside.")


@figure("n23-melh-ramanujan", size=(FULL * 0.85, 2.0), alt=ALT)
def ramanujan(c):
    x0, x1, y = -5.0, 2.7, 1.55
    c.view(x0, x1, -y, y)
    c.path([(x0, -y), (DELTA, -y), (DELTA, y), (x0, y)], color=None, closed=True, fill=tint("series1", 0.87), layer=1)
    c.segment((DELTA, -y), (DELTA, y), color="muted", width=0.6, dash="dashed")
    c.segment((x0, 0), (x1, 0), color="muted", width=0.5)
    c.label((DELTA, -1.2), r"\delta", pos="right", size="footnotesize", gap=3)
    for x, col, name, pos in ((C, "series1", "c", "left"), (-N - 0.5, "series3", r"-N - \tfrac12", "left")):
        c.segment((x, -y), (x, y), color=col, width=1.4)
        c.path([(x, 0.5), (x, 0.9)], color=col, width=1.4, arrow="->")
        c.label((x, -1.2), name, pos=pos, size="footnotesize", gap=4)
    e = 0.09
    for k in range(-N - 1, 3):
        col = "series2" if k in POLES else "muted"
        c.segment((k - e, -e), (k + e, e), color=col, width=1.4)
        c.segment((k - e, e), (k + e, -e), color=col, width=1.4)
        c.label((k, 0), str(k), pos="below", size="scriptsize", color=col, gap=5)
