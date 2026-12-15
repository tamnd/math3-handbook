"""F2, Chapter 8, fig:lsk-tarski-vaught. Left: the Tarski-Vaught test passes, since one witness of phi(a, y) lies in A.
Right: N in Z, where the formula y < x at x = 0 has the witnesses -1, -2, -3, ... and none of them lies in N.

The program checks the right panel: the witnesses of y < 0 among the integers drawn are exactly the negative ones,
and none is a natural number.
"""

from mhb.figlib import FULL, figure

DRAWN = range(-3, 4)
WIT = [y for y in DRAWN if y < 0]
assert WIT == [-3, -2, -1] and not any(y >= 0 for y in WIT)

ALT = ("Two panels. Left: a large box B with a smaller box A inside on its left. Two points a 1 and a 2 lie in A. Three "
       "accent dots are witnesses of phi of a and y: one filled dot inside A, two hollow dots in B outside A. A note says "
       "that the test passes. Right: the integers from minus 3 to 3 on a line, with the natural numbers 0 to 3 marked as "
       "A. At x equal to 0 the formula y less than x has the witnesses minus 1, minus 2, minus 3, all hollow and outside "
       "N. A note says that no witness lies in N, so the test fails.")

H_IN = 1.5


@figure("f2-lsk-tarski-vaught", size=(FULL, H_IN), alt=ALT)
def tv(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    y0, y1 = 0.6, H - 0.05
    c.rounded_rect(0.05, y0, 6.0, y1, 0.2, color="muted", width=0.5)
    c.label((5.85, y1 - 0.1), r"\mathfrak{B}", pos="below left", size="small", color="muted")
    c.rounded_rect(0.3, y0 + 0.2, 3.0, y1 - 0.2, 0.2, color="accent", width=0.5)
    c.label((0.45, y1 - 0.3), r"\mathfrak{A}", pos="below right", size="small", color="accent")
    c.point((0.9, 1.5), label=r"a_1", pos="below")
    c.point((1.7, 2.0), label=r"a_2", pos="below")
    c.point((2.3, 2.7), color="accent", label=r"b", pos="right")
    c.point((3.9, 2.6), color="accent", hollow=True)
    c.point((5.0, 1.3), color="accent", hollow=True)
    c.text((4.45, 2.05), "witnesses of", size="footnotesize", color="accent")
    c.label((4.45, 1.65), r"\varphi(a_1, a_2, y)", pos="center", size="footnotesize", color="accent")
    c.label((3.05, 0.25), r"\text{one witness in } A\text{: the test passes}", pos="center", size="footnotesize")
    x0, dx, yl = 7.05, 0.85, 1.85
    c.segment((x0 - 0.3, yl), (x0 + 6.3 * dx, yl), color="light", width=0.4)
    for y in DRAWN:
        x = x0 + (y + 3) * dx
        if y in WIT:
            c.point((x, yl), color="accent", hollow=True, label=rf"{y}", pos="below")
        else:
            c.point((x, yl), label=rf"{y}", pos="below", color="ink")
    c.segment((x0 + 3 * dx - 0.15, yl + 0.45), (x0 + 6 * dx + 0.15, yl + 0.45), color="ink", width=1.0)
    c.label((x0 + 4.5 * dx, yl + 0.45), r"\mathbb{N}", pos="above", size="footnotesize")
    c.label((x0 + 1 * dx, yl + 0.45), r"y < 0", pos="above", size="footnotesize", color="accent")
    c.label((x0 + 3 * dx, 0.25), r"\text{no witness in } \mathbb{N}\text{: the test fails}", pos="center", size="footnotesize")
