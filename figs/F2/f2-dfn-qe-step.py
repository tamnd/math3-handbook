"""F2, Chapter 9, fig:dfn-qe-step. The formula exists y (x1 < y and x2 < y and y < x3 and y < x4) in a dense order:
the lower bounds x1, x2 lie below the upper bounds x3, x4, and y is found in the gap between x2 and x3.

The program checks, on the sample values drawn, that the four conditions xi < xj hold and that the midpoint of the gap
is a witness for y.
"""

from mhb.figlib import FULL, figure

X = {1: 1.0, 2: 2.0, 3: 4.0, 4: 5.0}
assert all(X[i] < X[j] for i in (1, 2) for j in (3, 4))
Y = 0.5 * (max(X[1], X[2]) + min(X[3], X[4]))
assert X[1] < Y and X[2] < Y and Y < X[3] and Y < X[4]

ALT = ("A horizontal line with four points x1, x2, x3, x4 from left to right. A brace under x1 and x2 says lower "
       "bounds, a brace under x3 and x4 says upper bounds. The gap between x2 and x3 is drawn thick in accent, with an "
       "accent point y in it. To the right: the formula exists y with the four conditions is equivalent to x i less "
       "than x j for i in 1, 2 and j in 3, 4.")

H_IN = 0.95


@figure("f2-dfn-qe-step", size=(FULL, H_IN), alt=ALT)
def qe_step(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, s, y = 0.5, 1.15, H - 0.8
    c.segment((x0, y), (x0 + 6.0 * s, y), color="light", width=0.4)
    c.segment((x0 + X[2] * s, y), (x0 + X[3] * s, y), color="accent", width=1.6)
    for i, v in X.items():
        c.point((x0 + v * s, y), label=rf"x_{i}", pos="above")
    c.point((x0 + Y * s, y), label=r"y", pos="above", color="accent")
    c.brace((x0 + X[2] * s + 0.1, y - 0.25), (x0 + X[1] * s - 0.1, y - 0.25), label=r"\text{lower}", size="footnotesize")
    c.brace((x0 + X[4] * s + 0.1, y - 0.25), (x0 + X[3] * s - 0.1, y - 0.25), label=r"\text{upper}", size="footnotesize")
    xr = x0 + 6.5 * s
    c.label((xr, y + 0.55), r"\exists y \, (x_1 < y \wedge x_2 < y", pos="right", size="footnotesize", gap=0)
    c.label((xr + 0.3, y), r"\wedge \ y < x_3 \wedge y < x_4)", pos="right", size="footnotesize", gap=0)
    c.label((xr, y - 0.6), r"\iff \textstyle\bigwedge_{i \leq 2 < j} x_i < x_j", pos="right", size="footnotesize",
            gap=0, color="accent")
