"""N24, Chapter 4, fig:abeq-slide. A bead on a wire: the start at the height h, the present height y, the length S(y).

The height along the wire falls all the time, which the program checks. The thick part of the wire goes from the
bead down to the ground. Its length is the number S(y) of the text.
"""

import math

from mhb.figlib import FULL, figure

H, END, NOW = 1.0, 2.2, 0.72


def height(x):
    u = x / END
    return H * ((1 - u) ** 1.7 + 0.075 * math.sin(2 * math.pi * u) * (1 - u))


GRID = [END * i / 400 for i in range(401)]
assert all(height(a) > height(b) for a, b in zip(GRID, GRID[1:]))
assert height(0) == H and abs(height(END)) < 1e-12
Y = height(NOW)

ALT = ("A curve falls from the point at the height h on the vertical axis to the ground on the right. A hollow dot "
       "marks its start. A filled dot marks the bead at the height y, and the part of the curve from the bead to the "
       "ground is thick, with the label S(y).")


@figure("n24-abeq-slide", size=(FULL * 0.72, 2.0), alt=ALT)
def slide(c):
    c.axes(0, 2.35, 0, 1.1, xlabel="", ylabel="", xticks=(), yticks=[Y, H], yticklabels=["y", "h"], over=0.04,
           zero="")
    c.helper((0, Y), (NOW, Y))
    c.function(height, 0, NOW, n=120, color="muted", width=1.0)
    c.function(height, NOW, END, n=200, color="series1", width=2.6)
    c.point((0, H), color="ink", hollow=True, r=2.2)
    c.point((NOW, Y), color="series2", r=3.0)
    c.label((1.25, height(1.25)), "S(y)", pos="above right", size="footnotesize", color="series1", gap=4)
    c.text((2.0, 0), "ground", pos="below", size="scriptsize", gap=3)
