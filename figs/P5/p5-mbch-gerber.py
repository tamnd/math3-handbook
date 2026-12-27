"""P5, Chapter 12, fig:mbch-gerber. The entropy of a bit after noise as a function of its entropy before.

f_q(v) = h(h^{-1}(v) * q) for q = 0.02, 0.11 and 0.25. The curves are drawn with p = h^{-1}(v) as the parameter. The
program checks the ends and that the chords lie above the curves.
"""

import math

from mhb.figlib import WIDE, figure


def h(p):
    return 0.0 if p in (0, 1) else -p * math.log2(p) - (1 - p) * math.log2(1 - p)


def star(a, b):
    return a * (1 - b) + (1 - a) * b


NOISE = (0.02, 0.11, 0.25)
GRID = [0.5 * (k / 80) ** 2 for k in range(80)] + [0.5]
CURVES = {q: [(h(p), h(star(p, q))) for p in GRID] for q in NOISE}
for q, pts in CURVES.items():
    assert pts[0] == (0, h(q)) and pts[-1] == (1, 1)
    slopes = [(y1 - y0) / (x1 - x0) for (x0, y0), (x1, y1) in zip(pts, pts[1:-1])]
    assert all(s < t for s, t in zip(slopes, slopes[1:]))

ALT = ("Axes from 0 to 1 with the entropy v and the function f_q(v). Three curves for q = 0.02, 0.11 and 0.25 start on "
       "the vertical axis at the heights 0.14, 0.50 and 0.81. They get steeper to the right and end together at (1, 1). "
       "A larger q gives a higher curve. A dashed straight line from (0, 0) to (1, 1) lies below all three.")
assert [round(h(q), 2) for q in NOISE] == [0.14, 0.50, 0.81]


@figure("p5-mbch-gerber", size=(WIDE, 2.9), alt=ALT)
def gerber(c):
    c.axes(0, 1, 0, 1, xlabel="v", ylabel="f_q(v)", xticks=[0.5, 1], yticks=[0.5, 1], over=0.12, zero="")
    c.label((0, 0), "0", pos="below left", size="footnotesize")
    c.segment((0, 0), (1, 1), color="ink", width=0.9, dash="dashed")
    for q, pts in CURVES.items():
        c.curve(pts, color="accent", width=1.2)
    c.point((1, 1), r=1.5)
    for q in NOISE:
        c.label((0.25, h(star(GRID[23], q))), f"q = {q:g}", pos="above left", size="footnotesize", gap=3)
