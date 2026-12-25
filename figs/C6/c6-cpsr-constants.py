"""C6, Chapter 10, fig:cpsr-constants. The constants C_0 and C_1 of thm:cpsr-stable-recovery against delta_2k.

The program checks the values 4.1877 and 8.4728 at 0.2, the values 2 and 4 at 0, and that both curves rise.
"""

import math

from mhb.figlib import FULL, figure


def constants(d):
    r = math.sqrt(2) * d / (1 - d)
    return 2 * (1 + r) / (1 - r), 4 * math.sqrt(1 + d) / ((1 - d) * (1 - r))


assert tuple(round(c, 4) for c in constants(0.2)) == (4.1877, 8.4728) and constants(0) == (2, 4)
D = [i / 400 for i in range(161)]
for c in (0, 1):
    v = [constants(d)[c] for d in D]
    assert v == sorted(v)

ALT = ("Two rising curves against delta from 0 to 0.41. The solid one starts at 2 and the dashed one at 4. At 0.2 they "
       "have the values 4.19 and 8.47. Near the dashed vertical line at 0.414 both leave the picture at the top.")


@figure("c6-cpsr-constants", size=(FULL * 0.7, 2.0), aspect="auto", alt=ALT)
def draw(a):
    a.axes(0, 0.45, 0, 32, xlabel=r"\delta_{2k}", ylabel="", xticks=[0.1, 0.2, 0.3], yticks=[10, 20, 30], over=0.02)
    a.segment((math.sqrt(2) - 1, 0), (math.sqrt(2) - 1, 32), color="muted", width=0.6, dash="dashed")
    for c, colour, dash, name, at in ((0, "series1", "solid", "C_0", 0.335), (1, "series2", "dashed", "C_1", 0.27)):
        a.polyline([(d, constants(d)[c]) for d in D if constants(d)[c] <= 32], color=colour, dash=dash, width=1.2)
        a.point((0.2, constants(0.2)[c]), color=colour)
        side = "below right" if c == 0 else "above left"
        a.label((at, constants(at)[c]), name, pos=side, size="scriptsize", color=colour)
