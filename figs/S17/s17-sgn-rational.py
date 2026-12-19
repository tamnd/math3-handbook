"""S17, Chapter 12, fig:sgn-rational (03-sgn-rational.md).

y = (x + 3)/((x - 1)(x + 1)): zero at -3, no value at -1 and 1 (dashed lines). Positive on (-3, -1) and (1, oo),
so 2/(x - 1) >= 1/(x + 1) on [-3, -1) and (1, oo).
"""
from mhb.figlib import WIDE, figure

r = lambda x: (x + 3) / ((x - 1) * (x + 1))
d = lambda x: 2 / (x - 1) - 1 / (x + 1)
assert all(abs(r(x) - d(x)) < 1e-12 for x in (-4, -2, 0, 2, 3))
assert r(-4) < 0 and r(-2) > 0 and r(0) < 0 and r(2) > 0 and r(-3) == 0


@figure("s17-sgn-rational", size=(WIDE, 2.8), aspect="auto", alt="The graph of x plus 3 over x minus 1 times x plus 1, in three pieces separated by dashed vertical lines at minus 1 and 1. It crosses the x-axis at minus 3. Thick segments on the x-axis mark the solution: from minus 3 up to minus 1, and to the right of 1.")
def rational(c):
    c.axes(-5.3, 4.3, -5, 5, xticks=[-5, -4, -3, -2, -1, 1, 2, 3, 4], yticks=[-4, -2, 2, 4],
           xticklabels=["-5", "-4", "-3", "-2", "", "", "2", "3", "4"], grid=True)
    c.label((-1, 0), "-1", pos="below left", size="footnotesize", gap=2.6)
    c.label((1, 0), "1", pos="below right", size="footnotesize", gap=2.6)
    for x0, x1 in ((-5.2, -1.02), (-0.98, 0.98), (1.02, 4.2)):
        c.function(r, x0, x1, color="series1", ymax=5, n=400)
    for v in (-1, 1):
        c.segment((v, -5), (v, 5), color="muted", width=0.5, dash="dashed")
    c.segment((-3, 0), (-1, 0), color="series1", width=2.4)
    c.segment((1, 0), (4.3, 0), color="series1", width=2.4)
    c.point((-3, 0), color="series1", r=2.2)
    for v in (-1, 1):
        c.point((v, 0), color="series1", hollow=True, r=2.2)
