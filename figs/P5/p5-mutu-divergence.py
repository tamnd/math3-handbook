"""P5, Chapter 2, fig:mutu-divergence. The divergence of two coins as a function of each of its two arguments.

Panel 1 shows d(0.5 || b) for a fair coin and the belief b. Panel 2 shows d(a || 0.5) = 1 - h(a). The program checks
the two costs 0.737 and 0.531 of the opening section and the bound 1 of the second function.
"""

import numpy as np

from mhb.figlib import FULL, figure


def term(a, b):
    return 0.0 if a == 0 else a * np.log2(a / b)


def d(a, b):
    return float(term(a, b) + term(1 - a, 1 - b))


BELIEF, CHANCE = d(0.5, 0.9), d(0.9, 0.5)
assert np.allclose([BELIEF, CHANCE], [0.737, 0.531], atol=5e-4)
TOP = 2.2
END = 0.5 * (1 - np.sqrt(1 - 2.0 ** (-2 * TOP)))   # d(0.5 || END) = TOP
assert np.isclose(d(0.5, END), TOP)
LEFT = [(b, d(0.5, b)) for b in np.concatenate([np.geomspace(END, 0.5, 90), 1 - np.geomspace(END, 0.5, 90)[::-1]])]
RIGHT = [(a, d(a, 0.5)) for a in np.linspace(0, 1, 201)]
assert max(y for _, y in RIGHT) == 1.0

ALT = ("Two curves shaped like a valley with the lowest point 0 at 0.5. Left: the curve rises without bound at 0 "
       "and at 1, and a dot at b = 0.9 has the height 0.737. Right: the curve ends at the height 1 at both ends, "
       "and a dot at a = 0.9 has the height 0.531.")


@figure("p5-mutu-divergence", size=(FULL, 2.1), panels=2, aspect="auto", alt=ALT)
def divergence(b, a):
    for c, pts, dot, letter, text in ((b, LEFT, BELIEF, "b", "0.737"), (a, RIGHT, CHANCE, "a", "0.531")):
        c.axes(0, 1, 0, TOP, xlabel=letter, ylabel="", xticks=[0.5, 0.9, 1], yticks=[1, 2], over=0.08)
        c.segment((1, 0), (1, TOP), color="muted", width=0.4, dash="dashed")
        c.curve(pts)
        c.helper((0.9, 0), (0.9, dot))
        c.point((0.9, dot), color="ink", r=1.8)
        c.label((0.88, dot), text, pos="left", size="footnotesize", gap=5)
    a.segment((0, 1), (1, 1), color="muted", width=0.4, dash="dashed")
    b.label((0.5, 1.45), "d(0.5 \\,\\Vert\\, b)", pos="center", color="accent")
    a.label((0.5, 1.45), "d(a \\,\\Vert\\, 0.5)", pos="center", color="accent")
    b.caption = "a wrong belief $b$"
    a.caption = "the belief in a fair coin"
