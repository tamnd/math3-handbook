"""S9, Chapter 10, fig:scl-lines. The scale 1 : 50 on a double number line: 1 cm over 50 cm, 4 cm over 200 cm and
8 cm over 400 cm."""

from mhb.figlib import FULL, figure
from _s9 import double_line, hop


@figure("s9-scl-lines", size=(FULL, 1.4), alt="A double number line. Top: length on the plan in centimetres, 0, 1, 4 and 8. Bottom: real length in centimetres, 0, 50, 200 and 400. Each pair is in the ratio 1 to 50.")
def lines(c):
    xs = double_line(c, [0, 1, 4, 8], [0, 50, 200, 400], length=10.0, gap=1.4, names=("plan (cm)", "room (cm)"),
                     marked=(3,))
    hop(c, xs[1], xs[2], 0.7 + 0.55, "\\times 4")
    hop(c, xs[2], xs[3], 0.7 + 0.55, "\\times 2")
