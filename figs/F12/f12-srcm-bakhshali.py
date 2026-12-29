"""F12, Chapter 1, fig:srcm-bakhshali. The five radiocarbon ages of the Bakhshali folios in Chivall et al. 2024,
Table 1 (years BP, with 1 sigma bars), the weighted mean of all five with its band, and the weighted mean of the four
folios without folio 16. Schematic drawing after the published numbers, not to scale on the folio axis."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

FOLIO = [15, 16, 23, 33, 55]
AGE = [1145, 1047, 1096, 1108, 1137]
ERR = [23, 23, 24, 26, 23]


def combine(t, s):
    w = [1 / x ** 2 for x in s]
    sw = sum(w)
    m = sum(a * b for a, b in zip(w, t)) / sw
    T = sum(a * (b - m) ** 2 for a, b in zip(w, t))
    return m, 1 / math.sqrt(sw), T


M5, E5, T5 = combine(AGE, ERR)
assert math.isclose(M5, 1106.7, abs_tol=0.05) and math.isclose(E5, 10.6, abs_tol=0.05)
assert math.isclose(T5, 11.45, abs_tol=0.005)
keep = [i for i in range(5) if FOLIO[i] != 16]
M4, E4, T4 = combine([AGE[i] for i in keep], [ERR[i] for i in keep])
assert math.isclose(M4, 1122.9, abs_tol=0.05) and math.isclose(E4, 11.96, abs_tol=0.005)
assert math.isclose(T4, 2.88, abs_tol=0.005)

Y0, Y1 = 1000, 1180
assert all(Y0 < a - e and a + e < Y1 for a, e in zip(AGE, ERR))

ALT = ("Five points with vertical error bars, one for each of folios 15, 16, 23, 33 and 55, against a vertical axis "
       "of radiocarbon age from 1000 to 1180 years BP. The point of folio 16 is at 1047 and drawn in a second colour; "
       "the others lie between 1096 and 1145. A shaded band around a solid line at 1107 shows the weighted mean of all "
       "five. A dashed line at 1123 shows the weighted mean of the four folios without folio 16.")

CAP = 0.12


@figure("f12-srcm-bakhshali", size=(4.25, 2.5), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0.4, 5.6, Y0, Y1, origin=(0.4, Y0), xlabel=r"\text{folio}", ylabel=r"\mathrm{BP}", xticks=[1, 2, 3, 4, 5],
           xticklabels=[str(f) for f in FOLIO], yticks=[1000, 1050, 1100, 1150], over=0.25)
    c.region([(0.6, M5 - E5), (5.4, M5 - E5), (5.4, M5 + E5), (0.6, M5 + E5)], color="series1")
    c.segment((0.6, M5), (5.4, M5), color="series1", width=style.VECTOR)
    c.segment((0.6, M4), (5.4, M4), color="series3", width=style.VECTOR, dash="dashed")
    for i, (a, e) in enumerate(zip(AGE, ERR)):
        x = i + 1
        col = "series2" if FOLIO[i] == 16 else "ink"
        c.segment((x, a - e), (x, a + e), color=col, width=style.VECTOR)
        c.segment((x - CAP, a - e), (x + CAP, a - e), color=col, width=style.VECTOR)
        c.segment((x - CAP, a + e), (x + CAP, a + e), color=col, width=style.VECTOR)
        c.point((x, a), color=col)
    c.label((5.4, M5), r"1107\pm 11", pos="below right", color="series1")
    c.label((5.4, M4), r"1123\pm 12", pos="above right", color="series3")
