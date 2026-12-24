"""T8, Chapter 6, fig:dbak-circles. One step of the extrapolation: zeros up to 4, new points up to 8, circle of radius 16.

The two quotients 8/4 and 16/8 are equal, as S_{J+1}/S_J and rho/S_{J+1} are. The program checks the estimate for one point l:
the quotient |E(l)/E(z)| for the simple zeros 1, ..., 4 is at most (2 * 8/16)^4 on the circle.
"""

from cmath import exp, pi

from mhb.figlib import figure

S, S1, RHO = 4, 8, 16
assert S1 * S1 == S * RHO


def e(z):
    v = 1
    for k in range(1, S + 1):
        v *= z - k
    return abs(v)


for l in range(S + 1, S1 + 1):
    assert max(e(l) / e(RHO * exp(2j * pi * t / 360)) for t in range(360)) <= (2 * S1 / RHO) ** S

ALT = ("A circle with the radius rho around 0. On the horizontal radius there are four filled points, then four hollow points, and "
       "then a gap as long as all of them up to the circle.")


@figure("t8-dbak-circles", size=(3.7, 3.2), alt=ALT)
def plot(c):
    c.view(-17.5, 20.5, -17.3, 17.3)
    c.circle((0, 0), RHO, color="ink", width=0.8)
    c.segment((-16.8, 0), (17.6, 0), color="muted", width=0.5)
    c.segment((0, 0), (-11.31, 11.31), color="muted", width=0.6)
    c.label((-5.6, 5.6), r"\rho", pos="above right")
    c.point((0, 0), "0", pos="below", r=1.4, color="muted", size="footnotesize")
    for k in range(1, S + 1):
        c.point((k, 0), color="series1", r=2.2)
    for k in range(S + 1, S1 + 1):
        c.point((k, 0), color="series2", hollow=True, r=2.2)
    c.label((S, -0.5), "S_J", pos="below", color="series1", size="footnotesize")
    c.label((S1, -0.5), "S_{J+1}", pos="below", color="series2", size="footnotesize")
    c.label((6, 0.4), "l", pos="above", color="series2")
