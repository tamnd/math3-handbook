"""S15, Chapter 3, fig:poly-check.

Carrying for 23 * 47: the coefficients of 8x^2 + 26x + 21 at x = 10, carried place by place:
[0, 8, 26, 21] -> [0, 8, 28, 1] -> [0, 10, 8, 1] -> [1, 0, 8, 1] = 1081.
"""
from mhb.figlib import WIDE, figure, style

ROWS = [[0, 8, 26, 21]]
for place in (3, 2, 1):
    r = list(ROWS[-1])
    t, r[place] = divmod(r[place], 10)
    r[place - 1] += t
    ROWS.append(r)
assert ROWS == [[0, 8, 26, 21], [0, 8, 28, 1], [0, 10, 8, 1], [1, 0, 8, 1]]
assert sum(d * 10 ** (3 - i) for i, d in enumerate(ROWS[-1])) == 23 * 47 == 1081
assert all(sum(d * 10 ** (3 - i) for i, d in enumerate(r)) == 1081 for r in ROWS)
HEAD = ["x^3", "x^2", "x", "1"]
CW, RH, GAP = 1.0, 0.5, 0.3


@figure("s15-poly-check", size=(WIDE, 2.4), alt="Four rows of four boxes under the headings x cubed, x squared, x and 1. The rows are 0, 8, 26, 21; then 0, 8, 28, 1; then 0, 10, 8, 1; then 1, 0, 8, 1. Curved arrows carry the tens one place to the left. The last row reads 1081.")
def check(c):
    n = len(ROWS)
    ytop = n * (RH + GAP)
    for j, h in enumerate(HEAD):
        c.label(((j + 0.5) * CW, ytop + 0.05), h, pos="center", size="footnotesize")
    for i, row in enumerate(ROWS):
        y0 = (n - 1 - i) * (RH + GAP)
        for j, v in enumerate(row):
            last = i == n - 1
            c.region([(j * CW + 0.08, y0), ((j + 1) * CW - 0.08, y0), ((j + 1) * CW - 0.08, y0 + RH),
                      (j * CW + 0.08, y0 + RH)], color="accent", k=0.85 if last else 0.97,
                     edge="accent" if last else "ink")
            c.label(((j + 0.5) * CW, y0 + RH / 2), str(v), pos="center", size="footnotesize")
        if i < n - 1:
            place = 3 - i
            xs, xe = (place + 0.5) * CW, (place - 0.5) * CW
            ym = y0 - GAP / 2
            c.path([(xs, y0 - 0.02), ((xs + xe) / 2, ym - 0.08), (xe, y0 - GAP + 0.02 + RH * 0 + 0.0)], color="accent",
                   width=style.CONSTR, arrow="->")
            c.text((4 * CW + 0.25, ym), f"carry {row[place] // 10} from {row[place]}", pos="right",
                   size="scriptsize", color="muted")
    c.text((4 * CW + 0.25, RH / 2), "1081", pos="right", size="footnotesize", color="accent")
