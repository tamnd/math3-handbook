"""S14, Chapter 2, fig:slp-opening. Two ramps at the same scale: ramp A climbs 2 m over 5 m across, ramp B climbs
3 m over 8 m across. Ramp B is higher, but ramp A has the larger slope, 2/5 = 16/40 against 3/8 = 15/40."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import plane, slope_triangle

U = 0.33


@figure("s14-slp-opening", size=(FULL * 0.9, 1.75), alt="Two right triangles on grids with squares of 1 m, at the same scale. Ramp A on the left has a horizontal leg of 5 and a vertical leg of 2. Ramp B on the right has a horizontal leg of 8 and a vertical leg of 3.")
def opening(c):
    slopes = []
    for name, run, rise, x in (("A", 5, 2, 0.0), ("B", 8, 3, 2.35)):
        P = plane(c, 0, run, 0, 3, ux=U, numbers=False, names=("", ""), at=(x, 0))
        s = slope_triangle(c, P, (0, 0), (run, rise), run=f"{run}\\text{{ m}}", rise=f"{rise}\\text{{ m}}")
        c.path([P((0, 0)), P((run, rise))], color="accent", width=1.6)
        c.text(P((run / 2, 3)), f"ramp {name}", pos="above", size="footnotesize")
        slopes.append(s)
    assert slopes == [Fraction(2, 5), Fraction(3, 8)] and slopes[0] > slopes[1]
