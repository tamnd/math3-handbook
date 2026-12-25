"""N12, Chapter 2, fig:sadj-opening. The eigenvalues theta + 2 pi k of the momentum A_theta on (0, 1).

-i u' = lambda u with u(1) = e^{i theta} u(0) holds for u = e^{i lambda x} exactly when e^{i lambda} = e^{i theta}, so
the eigenvalues are theta + 2 pi k. The program checks this for a few theta and k, and that the set of eigenvalues
at theta = 2 pi is the set at theta = 0.
"""

import cmath
import math

from mhb.figlib import figure

PI = math.pi
KS = range(-2, 2)
for th in (0.0, 1.0, PI, 5.0):
    for k in KS:
        lam = th + 2 * PI * k
        assert abs(cmath.exp(1j * lam) - cmath.exp(1j * th)) < 1e-12
assert sorted(round(2 * PI + 2 * PI * k, 9) for k in range(-3, 2)) == sorted(round(2 * PI * k, 9) for k in range(-2, 3))

ALT = ("Four parallel lines of slope 1 over the interval of theta from 0 to 2 pi: the eigenvalues theta + 2 pi k for "
       "k = -2, -1, 0, 1, from -4 pi to 4 pi. Dots mark the periodic case theta = 0, at the multiples of 2 pi, and the "
       "antiperiodic case theta = pi, at the odd multiples of pi. Each line ends at the height where the next one "
       "starts.")


@figure("n12-sadj-opening", size=(3.6, 2.6), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, 2 * PI, -4 * PI, 4 * PI, xlabel=r"\theta", ylabel=r"\lambda", xticks=[PI, 2 * PI],
           xticklabels=["", r"2\pi"], yticks=[-4 * PI, -2 * PI, 2 * PI, 4 * PI],
           yticklabels=[r"-4\pi", r"-2\pi", r"2\pi", r"4\pi"], over=0.8, origin=(0, 0))
    c.label((PI, 0), r"\pi", pos="below right", size="footnotesize")
    c.helper((PI, -4 * PI), (PI, 4 * PI))
    for k in KS:
        c.curve([(0, 2 * PI * k), (2 * PI, 2 * PI * k + 2 * PI)], color="accent")
        c.point((0, 2 * PI * k), color="accent", r=1.6)
        c.point((PI, PI + 2 * PI * k), color="accent", hollow=True, r=1.6)
    c.label((1.55 * PI, 1.55 * PI + 2 * PI), r"k = 1", pos="above left", size="scriptsize", color="accent", gap=2)
    c.label((1.55 * PI, 1.55 * PI - 4 * PI), r"k = -2", pos="below right", size="scriptsize", color="accent", gap=2)
