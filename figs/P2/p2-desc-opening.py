"""P2, Chapter 1, fig:desc-opening (index.md). The ten sleep differences of Student (1908) as dots, and their box plot.

The differences, drug 2 minus drug 1, are copied from the table of student1908. The dots sit on a line, with the
two copies of 1.3 stacked. The mean 1.58 and the median 1.3 are marked under the line. The box plot below uses the
quartiles of S13 (the medians of the lower and the upper half), 1.0 and 1.8, the fences Q1 - 1.5 IQR = -0.2 and
Q3 + 1.5 IQR = 3.0, and whiskers to the most extreme values inside the fences, 0.0 and 2.4. The program checks these
numbers.
"""

from statistics import mean, median

from mhb.figlib import FULL, figure, style, tint

X = [1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6, 1.4]
S = sorted(X)
Q1, Q3 = median(S[:5]), median(S[5:])
LO, HI = Q1 - 1.5 * (Q3 - Q1), Q3 + 1.5 * (Q3 - Q1)
INSIDE = [x for x in S if LO <= x <= HI]
assert abs(mean(X) - 1.58) < 1e-9 and abs(median(X) - 1.3) < 1e-9
assert (Q1, Q3) == (1.0, 1.8) and abs(LO + 0.2) < 1e-9 and abs(HI - 3.0) < 1e-9
assert (min(INSIDE), max(INSIDE)) == (0.0, 2.4)

ALT = ("Ten dots on a line from 0 to 5 hours: nine between 0 and 2.4, two of them stacked at 1.3, and one far out at "
       "4.6. Under the line, marks at the median 1.3 and the mean 1.58. Below, a box plot with the box from 1.0 to "
       "1.8, whiskers to 0 and 2.4, a dashed fence at 3.0 and the point 4.6 beyond it.")


@figure("p2-desc-opening", size=(FULL, 1.7), aspect="auto", alt=ALT)
def opening(a):
    y0 = 1.0
    a.segment((-0.3, y0), (5.2, y0), color="ink", width=style.AXIS)
    for t in range(6):
        a.tick((t, y0), (0, 1))
        a.label((t, y0), str(t), pos="below", size="footnotesize", gap=2.6)
    a.text((5.2, y0), "hours", pos="right", size="footnotesize")
    seen = {}
    for x in X:
        k = seen.get(x, 0)
        seen[x] = k + 1
        a.point((x, y0 + 0.13 + 0.17 * k), color="accent", r=1.9)
    a.segment((1.58, y0 + 0.55), (1.58, y0 + 0.85), color="ink", width=style.CTRL)
    a.label((1.58, y0 + 0.85), r"\bar{x} = 1.58", pos="above right", size="footnotesize")
    a.segment((1.3, y0 + 0.55), (1.3, y0 + 0.85), color="muted", width=style.CTRL, dash="dashed")
    a.label((1.3, y0 + 0.85), r"\text{median } 1.3", pos="above left", size="footnotesize", color="muted")
    yb, hb = 0.0, 0.18
    a.polygon([(Q1, yb - hb), (Q3, yb - hb), (Q3, yb + hb), (Q1, yb + hb)], fill=tint("accent"), color="ink")
    a.segment((1.3, yb - hb), (1.3, yb + hb), color="ink", width=style.CURVE)
    a.segment((min(INSIDE), yb), (Q1, yb), color="ink")
    a.segment((Q3, yb), (max(INSIDE), yb), color="ink")
    for w in (min(INSIDE), max(INSIDE)):
        a.segment((w, yb - hb / 2), (w, yb + hb / 2), color="ink")
    a.segment((HI, yb - 0.3), (HI, yb + 0.3), color="muted", dash="dashed", width=style.CTRL)
    a.label((HI, yb - 0.3), r"\text{fence } 3.0", pos="below", size="footnotesize", color="muted")
    a.point((4.6, yb), color="accent", hollow=True, r=2.0)
    a.label((4.6, yb), "4.6", pos="right", size="footnotesize")
