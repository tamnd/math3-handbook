"""G12, Chapter 2, fig:gexp-domain.

The plane of the norms (|X|, |Y|). The lines |X| + |Y| = ln 2 (C = 1) and |X| + |Y| = (ln 2)/2 (C = 2), and for C = 1 the
lines on which the bound (pi^2/6) (r/ln 2)^(N + 1) after the degree N = 10 is 0.1 and 0.01. The point (0.3, 0.4).

The program checks r = 0.537 and r = 0.436 for the dashed lines, and that 0.7 is a little more than ln 2.
"""

import math

from mhb.figlib import WIDE, figure

L, N = math.log(2), 10


def level(e):
    return L * (6 * e / math.pi ** 2) ** (1 / (N + 1))


assert abs(level(0.1) - 0.5374) < 1e-3 and abs(level(0.01) - 0.4359) < 1e-3, (level(0.1), level(0.01))
assert all(abs(math.pi ** 2 / 6 * (level(e) / L) ** (N + 1) - e) < 1e-12 for e in (0.1, 0.01))
assert 0 < 0.7 - L < 0.007
LINES = [(L, "accent", 1.3, "solid", "C = 1"), (level(0.1), "ink", 0.8, "dashed", r"0.1"),
         (level(0.01), "ink", 0.8, "dotted", r"0.01"), (L / 2, "ink", 1.2, "solid", "C = 2")]
ALT = ("A quarter of a plane with four parallel lines from one axis to the other. The region below the outer line is shaded. A "
       "point lies just beyond the outer line.")


@figure("g12-gexp-domain", size=(WIDE, 2.6), alt=ALT)
def picture(c):
    c.region([(0, 0), (L, 0), (0, L)], color="accent", k=0.9)
    c.axes(0, 0.76, 0, 0.76, xlabel="|X|", ylabel="|Y|", xticks=[0.2, 0.4, 0.6], yticks=[0.2, 0.4, 0.6], over=0.05, zero="")
    for k, (r, color, width, dash, name) in enumerate(LINES):
        c.path([(r, 0), (0, r)], color=color, width=width, dash=dash)
        y = 0.72 - 0.085 * k
        c.path([(0.62, y), (0.72, y)], color=color, width=width, dash=dash)
        c.label((0.72, y), name, pos="right", gap=4, size="footnotesize")
    c.point((0.3, 0.4), "(0.3, 0.4)", pos="above right", r=2.0, gap=2, size="footnotesize")
