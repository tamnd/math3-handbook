"""N24, Chapter 2, fig:fdet-multiplicity. The polynomial (1 - z)^2 - e z^2 near z = 1 for e = 0, .01 and -.01.

The program checks the zeros 1/(1 + .1) = .909 and 1/(1 - .1) = 1.111 for e = .01, the double zero for e = 0, and
that the values for e = -.01 are positive.
"""

from mhb.figlib import FULL, figure


def d(z, e):
    return (1 - z) ** 2 - e * z * z


ZEROS = (1 / 1.1, 1 / 0.9)
for _z, _v in zip(ZEROS, (0.909, 1.111)):
    assert abs(d(_z, 0.01)) < 1e-15 and abs(_z - _v) < 5e-4
assert d(1, 0) == 0 and min(d(z / 1000, -0.01) for z in range(600, 1400)) > 0.0098

ALT = ("Three curves near 1, each open upward. The solid curve touches the axis at a dot at 1. The dashed curve lies "
       "below it and crosses the axis at two dots near 0.909 and 1.111. The dotted curve lies above the axis.")


@figure("n24-fdet-multiplicity", size=(FULL * 0.78, 2.4), aspect="auto", alt=ALT)
def multiplicity(c):
    c.axes(0.7, 1.3, -0.02, 0.1, xlabel=r"\lambda", ylabel=r"D(\lambda)", xticks=[0.8, 1.2],
           yticks=[0.05, 0.1], over=0.006, zero="", origin=(0.7, 0))
    c.segment((1.3, 0), (1.33, 0), color="ink", width=0.5)
    for e, col, dash in ((0, "series1", "solid"), (0.01, "series2", "dashed"), (-0.01, "series3", "dotted")):
        c.function(lambda z, e=e: d(z, e), 0.7, 1.3, n=200, color=col, width=1.2, dash=dash)
    c.point((1, 0), color="series1", r=2.0)
    c.points([(z, 0) for z in ZEROS], color="series2", r=2.0)
    c.label((1, 0), "1", pos="below", size="footnotesize", gap=15)
    c.label((ZEROS[0], 0), "0.909", pos="below left", size="scriptsize", color="series2", gap=3)
    c.label((ZEROS[1], 0), "1.111", pos="below right", size="scriptsize", color="series2", gap=3)
    c.label((1.02, d(1.02, -0.01)), r"\varepsilon = -0.01", pos="above", size="scriptsize", color="series3", gap=5)
    c.label((1.24, d(1.24, 0.01)), r"\varepsilon = 0.01", pos="below right", size="scriptsize", color="series2", gap=3)
    c.label((0.76, d(0.76, 0)), r"\varepsilon = 0", pos="below left", size="scriptsize", color="series1", gap=2)
