"""C6, Chapter 4, fig:fltr-types. The taps and the amplitudes of one filter of each of the four types.

The program checks the formulas (2 + cos w)/3, cos(w/2)^3, sin w and sin(w/2)^3 and the forced zeros at 0 and pi."""

import cmath
import math

from mhb.figlib import FULL, figure

from _ltis import Ax

PI = math.pi
TYPES = [
    ("I", [1 / 6, 4 / 6, 1 / 6], 1, lambda w: (2 + math.cos(w)) / 3, ()),
    ("II", [1 / 8, 3 / 8, 3 / 8, 1 / 8], 1, lambda w: math.cos(w / 2) ** 3, (PI,)),
    ("III", [1 / 2, 0, -1 / 2], 1j, lambda w: math.sin(w), (0, PI)),
    ("IV", [-1 / 8, 3 / 8, -3 / 8, 1 / 8], 1j, lambda w: math.sin(w / 2) ** 3, (0,)),
]
for _, h, unit, a, zeros in TYPES:
    m = len(h) - 1
    for i in range(101):
        w = PI * i / 100
        s = sum(v * cmath.exp(-1j * n * w) for n, v in enumerate(h))
        assert abs(s - unit * cmath.exp(-0.5j * m * w) * a(w)) < 1e-14
    assert all(abs(a(z)) < 1e-15 for z in zeros)

ALT = ("Two rows of four plots. The upper row has the taps of types I to IV: three symmetric, four symmetric, three "
       "antisymmetric with a middle tap 0, and four antisymmetric. The lower row has the amplitudes from 0 to pi. Type "
       "I falls from 1 to one third. Type II falls to 0 at pi. Type III is 0 at both ends. Type IV starts at 0.")


@figure("c6-fltr-types", size=(FULL, 2.6), panels=8, cols=4, aspect="auto", share=False, alt=ALT)
def types(cs):
    for i, (name, h, _, a, zeros) in enumerate(TYPES):
        c = cs[i]
        c.view(-0.25, 1.3, -0.1, 1.15)
        ax = Ax(c, (-0.5, 3.5), (-0.6, 0.75), 1.05, 0.95, xticks=[(1, ""), (2, ""), (3, "3")] if name != "III" else
                [(1, ""), (2, ""), (3, "")], yticks=[(-0.5, ""), (0.5, "")], origin=(-0.5, 0), xlabel="n", over=0.07)
        ax.stems(list(enumerate(h)), color="series1")
        c.caption = f"type {name}"
        c = cs[i + 4]
        c.view(-0.25, 1.3, -0.25, 1.05)
        ax = Ax(c, (0, PI), (0, 1.1), 1.05, 0.9, xticks=[(PI / 2, ""), (PI, r"\pi")], yticks=[(1, "1")],
                xlabel=r"\omega", over=0.07)
        ax.curve([(PI * j / 200, a(PI * j / 200)) for j in range(201)], color="series1", width=1.1)
        for z in zeros:
            c.point(ax(z, 0), color="series2", r=1.8)
