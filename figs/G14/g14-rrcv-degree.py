"""G14, Chapter 6, fig:rrcv-degree. A curve with two components that meet in two points, and the zeros of a section."""

import numpy as np

from mhb.figlib import FULL, figure

M = 0.35                      # the first component is y = M x^2 - 1, the second is y = 0.25 x + 0.45


def first(x):
    return M * x * x - 1


def second(x):
    return 0.25 * x + 0.45


MEET = sorted(np.roots([M, -0.25, -1.45]).real)
assert len(MEET) == 2 and all(abs(first(x) - second(x)) < 1e-12 for x in MEET)
ZEROS1 = [(-0.95, 2), (0.9, 1)]          # the place on the component and the multiplicity
ZEROS2 = [(-0.6, 1), (3.55, 1)]
assert all(abs(x - m) > 0.4 for x, _ in ZEROS1 + ZEROS2 for m in MEET)
D1, D2 = (sum(m for _, m in z) for z in (ZEROS1, ZEROS2))
assert (D1, D2) == (3, 2)

ALT = ("A parabola and a line that cross in two points, which are marked by empty rings. The parabola has two dots with the numbers 2 and 1, and the label "
       "degree 3. The line has two dots with the numbers 1 and 1, and the label degree 2. To the right is the sum 5.")


@figure("g14-rrcv-degree", size=(FULL, 2.2), alt=ALT)
def degree(c):
    x = np.linspace(-2.75, 3.1, 121)
    c.polyline([(a, first(a)) for a in x], color="series1", width=1.4)
    c.segment((-3.3, second(-3.3)), (4.5, second(4.5)), color="series2", width=1.4)
    for f, zeros, col, side in ((first, ZEROS1, "series1", "below"), (second, ZEROS2, "series2", "above")):
        for a, m in zeros:
            c.point((a, f(a)), color=col, r=2.8)
            c.label((a, f(a) + (0.1 if side == "above" else -0.1)), str(m), pos=side, size="small", color=col)
    for a in MEET:
        c.point((a, second(a)), color="ink", hollow=True, r=2.6)
    c.label((-2.8, first(-2.75)), "C_1", pos="above", size="small", color="series1")
    c.label((-3.3, second(-3.3)), "C_2", pos="left", size="small", color="series2")
    for y, text, col in ((0.75, rf"\deg\mathcal{{L}}|_{{C_1}} = {D1}", "series1"),
                         (0.1, rf"\deg\mathcal{{L}}|_{{C_2}} = {D2}", "series2"),
                         (-0.7, rf"\deg\mathcal{{L}} = {D1 + D2}", "ink")):
        c.label((5.3, y), text, pos="right", size="small", color=col)
