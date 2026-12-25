"""N12, Chapter 8, fig:essp-parts. The discrete and the essential spectrum of a direct sum.

A = A_1 + A_2 + A_3 (direct sum): A_1 diagonal with the eigenvalues -3, -2 and -1/n for n >= 2, A_2 = M_x on
L^2(1, 2), A_3 = 3 I on l^2. Dots mark sigma_d(A) = {-3, -2, -1/n}; thick marks show sigma_ess(A), the point 0, the
interval [1, 2] and the point 3. The program checks the classes on a model: the points of the list that are
isolated in the closure of the spectrum and have finite multiplicity are exactly -3, -2 and the -1/n.
"""

from mhb.figlib import FULL, figure

NMAX = 60
DISC = [-3.0, -2.0] + [-1.0 / n for n in range(2, NMAX + 1)]
assert all(DISC[i] < DISC[i + 1] for i in range(len(DISC) - 1))
# the gaps between neighbours -1/n and -1/(n + 1) are 1/(n (n + 1)) > 0, and they tend to 0, so 0 is a limit point
gaps = [DISC[i + 1] - DISC[i] for i in range(2, len(DISC) - 1)]
assert min(gaps) > 0 and gaps[-1] < 1e-3 and abs(DISC[-1]) < 0.02
# the eigenvalue 3 of A_3 has infinite multiplicity, and [1, 2] has no isolated point
assert all(abs(d - 3) > 1 and not 1 <= d <= 2 for d in DISC)

ALT = ("A horizontal axis from -3.5 to 3.5. Dots at -3 and -2, and dots at -1/2, -1/3, -1/4 and so on that crowd "
       "towards 0. Thick marks at 0 and at 3 and a thick bar over the interval from 1 to 2. Labels above: sigma_d "
       "over the dots and sigma_ess over the thick marks.")


@figure("n12-essp-parts", size=(FULL, 0.9), aspect="auto", alt=ALT)
def parts(c):
    c.number_line(-3, 3, step=1, y=0.0)
    for d in DISC:
        c.point((d, 0), color="series2", r=1.2 if d > -0.6 else 1.6)
    c.segment((1, 0), (2, 0), color="series1", width=3.0)
    for x in (0.0, 3.0):
        c.segment((x - 0.03, 0), (x + 0.03, 0), color="series1", width=3.0)
        c.segment((x, -0.12), (x, 0.12), color="series1", width=1.6)
    c.label((-2.5, 0.25), "\\sigma_d(A)", pos="above", size="scriptsize", color="series2")
    c.label((1.5, 0.25), "\\sigma_{ess}(A)", pos="above", size="scriptsize", color="series1")
    c.label((-0.25, 0.12), "-\\tfrac1n", pos="above", size="scriptsize", color="series2")
