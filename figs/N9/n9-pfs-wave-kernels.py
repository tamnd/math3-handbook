"""N9, Chapter 11, fig:pfs-wave-kernels. The kernels W_1 of the wave equation in the dimensions 1, 2 and 3.

The densities stand against the distance r from the origin. The program checks the total mass 1 for n = 1 and n = 2 and
the value 0.159 at the origin for n = 2.
"""

import math

from mhb.figlib import FULL, figure


def disc(r):
    return 1 / (2 * math.pi * math.sqrt(1 - r * r))


N = 20000
MASS = sum(2 * math.pi * math.sin(a) * disc(math.sin(a)) * math.cos(a)
           for a in [math.pi / 2 * (i + 0.5) / N for i in range(N)]) * math.pi / 2 / N
assert abs(MASS - 1) < 1e-6 and 2 * 0.5 == 1
assert f"{disc(0):.3f}" == "0.159"
END = math.sqrt(1 - 1 / (2 * math.pi) ** 2)
assert abs(disc(END) - 1) < 1e-9

ALT = ("Three panels against the distance r from 0 to 1.4. For n = 1 the density is the constant 1/2 up to r = 1 and "
       "0 after it. For n = 2 it begins at 0.159, rises slowly and goes to infinity at r = 1, and is 0 after it. For "
       "n = 3 it is 0, and an arrow stands at r = 1 with the number 1 for the mass.")


@figure("n9-pfs-wave-kernels", size=(FULL * 0.95, 1.7), panels=3, share=False, aspect="auto", alt=ALT)
def draw(one, two, three):
    for c, ticks, labels, name in ((one, [0.5], [r"\frac12"], "$n = 1$"),
                                   (two, [disc(0)], [r"\frac{1}{2\pi}"], "$n = 2$"), (three, (), None, "$n = 3$")):
        c.axes(0, 1.4, 0, 1, xlabel="r", ylabel="", xticks=[1], yticks=ticks, yticklabels=labels, over=0.08, zero="")
        c.path([(1, 0), (1.4, 0)], color="series1", width=1.5)
        c.caption = name
    one.helper((1, 0), (1, 0.5))
    one.path([(0, 0.5), (1, 0.5)], color="series1", width=1.5)
    two.helper((1, 0), (1, 1))
    two.path([(r, disc(r)) for r in [END * math.sin(math.pi / 2 * i / 120) for i in range(121)]], color="series1",
             width=1.5)
    three.path([(0, 0), (1, 0)], color="series1", width=1.5)
    three.arrow((1, 0), (1, 0.8), color="series1", width=1.5)
    three.label((1, 0.8), "1", pos="above", size="footnotesize", color="series1")
