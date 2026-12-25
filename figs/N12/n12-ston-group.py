"""N12, Chapter 5, fig:ston-group. The rotation group of the circle on f = e_1 + (i/2) e_2.

R(s) f = exp(i s) e_1 + (i/2) exp(2 i s) e_2, so (Re <e_1, R(s) f>, Re <e_2, R(s) f>) = (cos s, -sin(2 s)/2).
(a) This orbit for 0 <= s <= 2 pi, a figure eight, with the points s = 0, pi/2, pi, 3 pi/2 (the two middle ones
meet at the origin). (b) Re R(s) f on [0, 2 pi] for s = 0, pi/3, 2 pi/3. The program computes R(s) f from its
coefficients, checks the orbit formula, and checks that Re R(s) f is the curve for s = 0 shifted by s.
"""

import numpy as np

from mhb.figlib import FULL, figure

COEF = {1: 1.0 + 0j, 2: 0.5j}


def rotated(s, theta):
    return sum(c * np.exp(1j * k * s) * np.exp(1j * k * theta) for k, c in COEF.items())


S = np.linspace(0, 2 * np.pi, 241)
ORBIT = [((np.exp(1j * s) * COEF[1]).real, (np.exp(2j * s) * COEF[2]).real) for s in S]
for s, (p, q) in zip(S, ORBIT):
    assert abs(p - np.cos(s)) < 1e-12 and abs(q + np.sin(2 * s) / 2) < 1e-12
TH = np.linspace(0, 2 * np.pi, 201)
SHIFTS = (0.0, np.pi / 3, 2 * np.pi / 3)
for s in SHIFTS:
    assert np.abs(rotated(s, TH).real - rotated(0.0, TH + s).real).max() < 1e-12
    assert np.abs(rotated(s, TH).real - (np.cos(TH + s) - np.sin(2 * (TH + s)) / 2)).max() < 1e-12

ALT = ("Two panels. Left: a figure-eight curve through the origin, spanning x from -1 to 1 and y from -0.5 to 0.5, "
       "with marked points at (1, 0) for s = 0, at the origin for s = pi/2 and 3 pi/2, and at (-1, 0) for s = pi. "
       "Right: three periodic curves on [0, 2 pi], each a shifted copy of the first, with values between about "
       "-1.3 and 1.3.")


@figure("n12-ston-group", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def group(a, b):
    a.axes(-1.25, 1.25, -0.7, 0.7, xlabel="", ylabel="", xticks=[-1, 1], yticks=[-0.5, 0.5], zero="", bare=("x-1", "x1"))
    a.curve([(float(p), float(q)) for p, q in ORBIT], color="series1")
    a.point((1, 0), label="s = 0", pos="above right", color="series1")
    a.point((0, 0), color="series1")
    a.label((0.6, -0.2), r"\tfrac{\pi}{2}, \tfrac{3\pi}{2}", color="series1", size="scriptsize")
    a.arrow((0.4, -0.16), (0.06, -0.025), color="muted", width=0.4)
    a.label((1, 0), "1", pos="below right", size="footnotesize")
    a.label((-1, 0), "-1", pos="below left", size="footnotesize")
    a.point((-1, 0), label=r"\pi", pos="above left", color="series1")
    b.axes(0, 2 * np.pi + 0.5, -1.6, 1.6, xlabel=r"\theta", ylabel="", xticks=[np.pi, 2 * np.pi],
           xticklabels=[r"\pi", r"2\pi"], yticks=[-1, 1])
    for s, col in zip(SHIFTS, ("series1", "series2", "series3")):
        b.curve([(float(t), float(v)) for t, v in zip(TH, rotated(s, TH).real)], color=col)
    b.label((0, 1.0), "s = 0", pos="above right", size="scriptsize", color="series1")
    a.caption = r"$(\operatorname{Re} \langle e_1, R(s) f \rangle, \operatorname{Re} \langle e_2, R(s) f \rangle)$"
    b.caption = r"$\operatorname{Re} R(s) f$ for $s = 0, \frac\pi3, \frac{2\pi}3$"
