"""A17, Chapter 6, fig:pert-gap. The two positions of the eigenvalues in the bound for the Sylvester equation with
Hermitian matrices: the eigenvalues of B in [a, b], those of A outside (a - delta, b + delta).

The numbers: [a, b] = [1, 2], delta = 0.5, the eigenvalues 1, 1.4, 2 of B and -0.3, 0.4, 2.6, 3.2 of A. The method: the
program checks the two conditions of the corollary, the center c = 1.5 and the half length r = 0.5, and the bounds
|lambda - c| >= r + delta for the eigenvalues of A and |mu - c| <= r for those of B, which the proof uses.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

a, b, delta = 1.0, 2.0, 0.5
c, r = (a + b) / 2, (b - a) / 2
MU = np.array([1.0, 1.4, 2.0])
LAM = np.array([-0.3, 0.4, 2.6, 3.2])
assert np.all((MU >= a) & (MU <= b))
assert not np.any((LAM > a - delta) & (LAM < b + delta))
assert np.isclose(c, 1.5) and np.isclose(r, 0.5)
assert np.all(np.abs(MU - c) <= r + 1e-12) and np.all(np.abs(LAM - c) >= r + delta - 1e-12)

ALT = ("Two horizontal number lines. On the upper line three colored dots lie in the marked interval from 1 to 2. "
       "On the lower line a light band covers the interval from 0.5 to 2.5, with no dots in it, and four black dots "
       "lie outside the band, two on each side. Braces mark the width delta of the band on each side of the interval, "
       "and the center c with the half length r.")

YB, YA = 1.0, 0.0


@figure("a17-pert-gap", size=(FULL, 1.9), aspect="auto", alt=ALT)
def gap(cv):
    cv.view(-0.8, 3.7, -0.75, 1.55)
    for y in (YB, YA):
        cv.path([(-0.7, y), (3.6, y)], color="ink", width=0.5, arrow="->")
    cv.region([(a - delta, YA - 0.12), (b + delta, YA - 0.12), (b + delta, YA + 0.12), (a - delta, YA + 0.12)],
              color="muted", k=0.8)
    cv.segment((a, YB), (b, YB), color="series1", width=2.2)
    for x in (a, b):
        cv.tick((x, YB), length=4.0)
        cv.tick((x, YA), length=4.0)
        cv.segment((x, YB), (x, YA), color="muted", dash="dashed", width=0.4)
    for x in MU:
        cv.point((x, YB), color="series1", r=2.2)
    for x in LAM:
        cv.point((x, YA), r=2.2)
    cv.label((a, YB), r"a", pos="above", gap=6)
    cv.label((b, YB), r"b", pos="above", gap=6)
    cv.point((c, YB), color="ink", hollow=True, r=1.6)
    cv.label((c, YB), r"c", pos="above", gap=6)
    cv.brace((c, YB + 0.32), (b, YB + 0.32), label=r"r", size="footnotesize")
    cv.brace((a, YA - 0.2), (a - delta, YA - 0.2), label=r"\delta", size="footnotesize")
    cv.brace((b + delta, YA - 0.2), (b, YA - 0.2), label=r"\delta", size="footnotesize")
    cv.label((-0.75, YB + 0.32), r"\text{eigenvalues of } B", pos="right", size="footnotesize")
    cv.label((-0.75, YA + 0.32), r"\text{eigenvalues of } A", pos="right", size="footnotesize")
