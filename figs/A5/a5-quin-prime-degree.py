"""A5, Chapter 9, fig:quin-prime-degree. A septic with exactly two nonreal roots.

g = (x^2 + 2) x (x^2 - 4)(x^2 - 16) and f = g - 2 = x^7 - 18x^5 + 24x^3 + 128x - 2. Left: the graph of f/1000 on
[-4.4, 4.4], with hollow dots at the roots 0, +-2, +-4 of g. Right: the seven roots of f. The program checks the
expansion, the values of g at the odd integers, that f has five real roots near the even integers and a nonreal
pair near +-i sqrt 2, and that f is Eisenstein at 2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

G = np.polymul(np.polymul([1, 0, 2], [1, 0]), np.polymul([1, 0, -4], [1, 0, -16]))
FC = np.polysub(G, [2])
assert list(FC) == [1, 0, -18, 0, 24, 0, 128, -2]
assert [int(np.polyval(G, k)) for k in (-5, -3, -1, 1, 3, 5)] == [-25515, 1155, -135, 135, -1155, 25515]
assert all(c % 2 == 0 for c in FC[1:]) and FC[-1] % 4 != 0
RS = np.roots(FC)
REAL = sorted(z.real for z in RS if abs(z.imag) < 1e-7)
CPX = [z for z in RS if abs(z.imag) > 1e-7]
assert len(REAL) == 5 and len(CPX) == 2
assert np.allclose(REAL, [-4, -2, 0, 2, 4], atol=0.02)
assert all(abs(abs(z.imag) - math.sqrt(2)) < 1e-3 and abs(z.real) < 0.01 for z in CPX)
S = 1000.0


def f(x):
    return np.polyval(FC, x) / S


ALT = ("Two panels. Left: the graph of the septic divided by 1000, which crosses the x-axis five times, near minus 4, "
       "minus 2, 0, 2 and 4, with hollow dots at these even integers. Right: the complex plane with five dots on the "
       "real axis near the same points and two dots near plus and minus i root 2 on the imaginary axis, joined by a "
       "dashed line.")


@figure("a5-quin-prime-degree", size=(FULL, 2.4), panels=2, share=False, ratios=(1.25, 1), alt=ALT)
def septic(a, b):
    a.axes(-4.6, 4.6, -3.2, 3.2, xlabel="x", ylabel="y", xticks=(-4, -2, 2, 4), xticklabels=("", "-2", "2", ""),
           yticks=(), zero="0")
    # The curve crosses the axis steeply at -4 and 4, so their labels sit below right, clear of it.
    a.label((-4, 0), "-4", pos="below right", size="footnotesize", gap=4)
    a.label((4, 0), "4", pos="below right", size="footnotesize", gap=4)
    a.function(f, -4.45, 4.45, n=400, ymax=3.2)
    for k in (-4, -2, 0, 2, 4):
        a.point((k, 0), color="ink", hollow=True, r=2.4)
    a.label((1.3, -2.7), r"y = f(x)/1000", pos="right", size="footnotesize")
    a.caption = r"five real roots near $0, \pm 2, \pm 4$"

    b.axes(-4.6, 4.6, -2.2, 2.2, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=(-4, -2, 2),
           yticks=(), zero="")
    for r in REAL:
        b.point((r, 0), color="accent", r=2.3)
    up = max(CPX, key=lambda z: z.imag)
    b.helper((up.real, up.imag), (up.real, -up.imag))
    b.point((up.real, up.imag), r"\approx i\sqrt 2", pos="right", color="accent", r=2.3, lcolor="ink",
            size="footnotesize")
    b.point((up.real, -up.imag), r"\approx -i\sqrt 2", pos="right", color="accent", r=2.3, lcolor="ink",
            size="footnotesize")
    b.caption = "the seven roots"
