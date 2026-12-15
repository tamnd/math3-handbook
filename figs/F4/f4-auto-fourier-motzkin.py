"""F4, Chapter 7, fig:auto-fourier-motzkin. The elimination of y from four inequalities.

The system is y <= x + 1 and y <= 4 - x (upper bounds on y), and y >= 1 - x and y >= x - 2 (lower bounds). Its set
of solutions is the quadrilateral with corners (0, 1), (1.5, 2.5), (3, 1) and (1.5, -0.5). Each pair of a lower and an
upper bound gives one inequality without y:

  1 - x <= x + 1   gives  0 <= x
  1 - x <= 4 - x   gives  1 <= 4
  x - 2 <= x + 1   gives  -2 <= 1
  x - 2 <= 4 - x   gives  x <= 3

so the projection on the x-axis is the interval [0, 3].
"""

from mhb.figlib import FULL, figure, tint

UP = [lambda x: x + 1, lambda x: 4 - x]
LO = [lambda x: 1 - x, lambda x: x - 2]
CORNERS = [(0, 1), (1.5, 2.5), (3, 1), (1.5, -0.5)]
for x, y in CORNERS:
    assert all(y <= f(x) + 1e-12 for f in UP) and all(y >= f(x) - 1e-12 for f in LO)
PAIRS = [(r"1 - x \le x + 1", r"0 \le x"), (r"1 - x \le 4 - x", r"1 \le 4"),
         (r"x - 2 \le x + 1", r"-2 \le 1"), (r"x - 2 \le 4 - x", r"x \le 3")]

ALT = ("Left: axes x and y with four lines. The lines y = x + 1 and y = 4 - x, in colour, are upper bounds on y; the "
       "lines y = 1 - x and y = x - 2 are lower bounds. The set of solutions is the shaded quadrilateral with "
       "corners (0, 1), (1.5, 2.5), (3, 1) and (1.5, -0.5). Its shadow on the x-axis, the interval from 0 to 3, is "
       "drawn thick. Right: four lines of text, one for each pair of a lower and an upper bound: 1 - x <= x + 1 "
       "gives 0 <= x; 1 - x <= 4 - x gives 1 <= 4; x - 2 <= x + 1 gives -2 <= 1; x - 2 <= 4 - x gives x <= 3.")


@figure("f4-auto-fourier-motzkin", size=(FULL, 2.6), alt=ALT)
def fm(c):
    c.view(-1.2, 8.4, -1.3, 3.5)
    c.axes(-1, 4, -1, 3, xticks=[1, 2, 3], yticks=[-1, 1, 2], over=0.25)
    c.region(CORNERS, color="accent", edge=None)
    c.segment((-1, 0), (2, 3), color="accent", width=0.6)
    c.segment((1, 3), (4, 0), color="accent", width=0.6)
    c.segment((-1, 2), (2, -1), color="ink", width=0.6)
    c.segment((1, -1), (4, 2), color="ink", width=0.6)
    c.segment((0, 0), (3, 0), color="accent", width=2.0)
    for (x, y) in CORNERS:
        c.point((x, y), r=1.3)
    c.text((-0.6, 0.6), r"$y \ge 1 - x$", pos="left", size="scriptsize")
    c.text((3.7, 1.4), r"$y \ge x - 2$", pos="right", size="scriptsize")
    c.text((1.85, 3.2), r"$y \le x + 1$", pos="left", size="scriptsize", color="accent")
    c.text((3.0, 1.9), r"$y \le 4 - x$", pos="right", size="scriptsize", color="accent")
    c.text((2.55, -0.35), "shadow", pos="right", size="scriptsize", color="accent")
    x0 = 5.3
    c.text((x0, 2.9), "lower $\\le$ upper", pos="right", size="footnotesize", color="muted")
    for k, (pair, res) in enumerate(PAIRS):
        y = 2.3 - 0.75 * k
        c.text((x0, y), "$" + pair + "$", pos="right", size="scriptsize")
        c.text((x0 + 0.3, y - 0.32), r"gives $" + res + "$", pos="right", size="scriptsize",
               color="accent" if "x" in res else "muted")
