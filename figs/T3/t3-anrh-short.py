"""T3, Chapter 12, fig:anrh-short. The exponents theta for primes in short intervals and their years."""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

ROWS = [(1936, F(3, 4), r"\frac34"), (1937, F(5, 8), r"\frac58"), (1972, F(7, 12), r"\frac{7}{12}"), (2026, F(17, 30), r"\frac{17}{30}")]
assert ROWS[1][1] == 1 - 1 / (2 + 4 * F(1, 6)) and ROWS[2][1] == 1 - 1 / F(12, 5) and ROWS[3][1] == 1 - 1 / F(30, 13)
assert all(a[1] > b[1] for a, b in zip(ROWS, ROWS[1:]))
NAMES = ["Tchudakoff", "Ingham", "Huxley", "Guth, Maynard"]
ALT = ("A falling staircase over the years from 1930 to 2030. The steps are at 0.75 in 1936, 0.625 in 1937, 0.583 in 1972 and 0.567 in 2026, "
       "each with a dot and a name. A dashed line at one half lies below all of them.")


@figure("t3-anrh-short", size=(FULL * 0.92, 2.5), aspect="auto", alt=ALT)
def short(c):
    c.axes(1930, 2032, 0.45, 0.8, xlabel="", ylabel=r"\theta", xticks=[1940, 1960, 1980, 2000, 2020], yticks=[0.5, 0.6, 0.7, 0.8],
           origin=(1930, 0.45), over=0.0, zero="")
    c.segment((1930, 0.5), (2032, 0.5), color="muted", dash="dashed", width=0.8)
    c.label((1990, 0.5), r"\text{Riemann hypothesis}", pos="below", size="footnotesize", color="muted")
    pts = []
    for i, (y, t, _) in enumerate(ROWS):
        end = ROWS[i + 1][0] if i < 3 else 2032
        pts += [(y, float(t)), (end, float(t))]
    c.path(pts, color="series1", width=1.2)
    for i, ((y, t, tex), name, pos) in enumerate(zip(ROWS, NAMES, ("right", "above right", "above right", "above left"))):
        c.point((y, float(t)), color="series1", r=2.2)
        c.label((y, float(t if i < 3 else ROWS[2][1])), rf"{tex} \ \text{{{name}}}", pos=pos, size="footnotesize", gap=5)
