"""N6, Chapter 11, fig:cvar-shell. The part of the volume of the unit ball in the shell 1 - eps < |x| < 1.

By the dilation rule the ball of radius 1 - eps has the volume (1 - eps)^n omega_n, so the shell holds the part
1 - (1 - eps)^n of the volume. The curves are drawn for n from 1 to 100 and eps = 0.1, 0.05 and 0.01. At n = 100
the parts are about 0.99997, 0.994 and 0.634.

The program checks these values.
"""

from mhb.figlib import FULL, figure


def part(n, e):
    return 1 - (1 - e) ** n


assert abs(part(100, 0.1) - 0.99997) < 1e-5 and abs(part(100, 0.05) - 0.994) < 1e-3
assert abs(part(100, 0.01) - 0.634) < 1e-3 and abs(part(1, 0.1) - 0.1) < 1e-12

ALT = ("A graph against the dimension n from 1 to 100 with three increasing curves, the part of the volume of the "
       "unit ball in a shell of width 0.1, 0.05 and 0.01. The first two rise quickly to almost 1. The third rises "
       "slowly and reaches about 0.63 at n = 100.")


@figure("n6-cvar-shell", size=(FULL, 1.9), aspect="auto", alt=ALT)
def shell(c):
    c.axes(0, 100, 0, 1, xlabel="n", ylabel="", xticks=[20, 40, 60, 80, 100], yticks=[0.5, 1], over=3)
    for e, col, x in ((0.1, "series1", 12), (0.05, "series2", 30), (0.01, "series3", 70)):
        c.path([(n, part(n, e)) for n in range(1, 101)], color=col, width=1.0)
        c.label((x, part(x, e)), r"\varepsilon = " + str(e), pos="below right", color=col)
