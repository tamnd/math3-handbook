"""S20, Chapter 4, fig:gsq-steps (02-gsq-nth-term.md).

The terms a_1 to a_5 as boxes in a row, with an arrow "times r" between neighbours. A brace under the row counts the
4 arrows: a_5 = a_1 r^4.
"""
from mhb.figlib import FULL, figure

N = 5
X = [2.2 * i for i in range(N)]
assert len(X) - 1 == 4


@figure("s20-gsq-steps", size=(FULL * 0.85, 1.05), alt="Five boxes in a row marked a 1 to a 5. Between neighbouring boxes there is an arrow marked times r. A brace under the row says 4 factors r, so a 5 equals a 1 times r to the 4th.")
def steps(c):
    for i, x in enumerate(X):
        c.rounded_rect(x - 0.55, -0.35, x + 0.55, 0.35, 0.12, color="ink")
        c.label((x, 0), f"a_{i + 1}", pos="center")
    for x0, x1 in zip(X, X[1:]):
        c.arrow((x0 + 0.65, 0), (x1 - 0.65, 0), color="accent")
        c.label(((x0 + x1) / 2, 0.02), "\\times r", pos="above", size="footnotesize", color="accent")
    c.brace((X[-1], -0.5), (X[0], -0.5), "4 \\text{ factors } r: \\; a_5 = a_1 r^4", size="footnotesize")
