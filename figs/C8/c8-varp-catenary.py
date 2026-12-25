"""C8, Chapter 3, fig:varp-catenary. The catenaries y = c cosh(x/c) through (0.5, 1) and (-0.5, 1).

With u = l/c the condition c cosh(l/c) = 1 becomes l = u/cosh u. The program finds the two solutions by bisection and
asserts c = 0.848338 and c = 0.235095 for l = 0.5, the maximum l* = 0.662743 at u* = 1.199679, where u tanh u = 1,
and that both curves go through the ends.
"""

import math

from varpkit import bisect

from mhb.figlib import figure, style

L = 0.5
US = bisect(lambda u: u * math.tanh(u) - 1, 1, 2)
LS = US / math.cosh(US)
assert abs(US - 1.199679) < 5e-7 and abs(LS - 0.662743) < 5e-7
U1 = bisect(lambda u: u / math.cosh(u) - L, 1e-9, US)
U2 = bisect(lambda u: u / math.cosh(u) - L, US, 6)
C, C1 = L / U1, L / U2
assert abs(C - 0.848338) < 5e-7 and abs(C1 - 0.235095) < 5e-7
assert all(abs(c * math.cosh(L / c) - 1) < 1e-12 for c in (C, C1))

XS = [-L + 2 * L * k / 200 for k in range(201)]
ALT = ("Two panels. On the left two curves join the points at x equal to minus one half and one half on the height 1: "
       "a shallow one with the lowest height 0.848 and a deep one with the lowest height 0.235. On the right the "
       "graph of u over cosh u rises to its largest value 0.663 and falls again; the level one half meets it at two "
       "points.")


@figure("c8-varp-catenary", size=(5.3, 2.5), panels=2, share=False, aspect="auto", alt=ALT)
def catenary(a, b):
    a.axes(-0.62, 0.62, 0, 1.12, xlabel="x", ylabel="y", xticks=(-0.5, 0.5), yticks=(), over=0.05, zero="")
    a.curve([(x, C * math.cosh(x / C)) for x in XS], color="series1")
    a.curve([(x, C1 * math.cosh(x / C1)) for x in XS], color="series2")
    for x in (-L, L):
        a.segment((x, 0), (x, 1), color="muted", width=style.CTRL, dash="dashed")
        a.point((x, 1), color="ink")
    a.label((0, C), "0.848", pos="below right", size="footnotesize", color="series1", gap=3)
    a.label((0, C1), "0.235", pos="below right", size="footnotesize", color="series2", gap=3)
    b.axes(0, 3.4, 0, 0.76, xlabel="u", ylabel=r"\ell", xticks=(1, 2, 3), yticks=(0.5,), over=0.03, zero="")
    b.curve([(3.4 * k / 200, 3.4 * k / 200 / math.cosh(3.4 * k / 200)) for k in range(201)], color="ink")
    b.segment((0, L), (3.4, L), color="muted", width=style.CTRL, dash="dashed")
    b.segment((0, LS), (US, LS), color="muted", width=style.CTRL, dash="dashed")
    b.label((0, LS), r"\ell^*", pos="left", size="footnotesize")
    b.point((US, LS), color="ink")
    b.point((U1, L), color="series1", r=2.4)
    b.point((U2, L), color="series2", r=2.4)
