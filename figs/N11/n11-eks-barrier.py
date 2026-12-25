"""N11, Chapter 10, fig:eks-barrier. The barrier of lem:eks-barrier in the plane, for a_1/a_0 = 1 and 2, on a log scale.

phi(x) = K (g(|x|^2) - 8^(-a/2)) with a = 2 a_1/a_0. g(s) = s^(-a/2) for s >= 1/16, and below it the Taylor polynomial of
order 2 at 1/16. The program checks phi >= 2 on Q_3 and the sign of A : D^2 phi outside the ball of radius 1/4.
"""

import math

from mhb.figlib import FULL, figure

FAR = 3 / math.sqrt(2)          # the farthest point of Q_3 from 0
END = 2 * math.sqrt(2)


def barrier(ratio):
    a = 2 * ratio
    e, s0 = -a / 2, 1 / 16

    def g(s):
        if s >= s0:
            return s ** e
        h = s - s0
        return s0 ** e + e * s0 ** (e - 1) * h + e * (e - 1) / 2 * s0 ** (e - 2) * h * h

    k = 2 / (g(FAR ** 2) - 8 ** e)
    return lambda r: k * (g(r * r) - 8 ** e)


CURVES = {}
for RATIO in (1, 2):
    F = barrier(RATIO)
    assert abs(F(FAR) - 2) < 1e-9 and abs(F(END)) < 1e-9
    RS = [END * i / 800 for i in range(801)]
    assert all(F(s) > F(t) for s, t in zip(RS, RS[1:]))
    for r in RS:
        if 0.26 < r < END - 0.01:
            h = 1e-3
            rr, tt = (F(r + h) - 2 * F(r) + F(r - h)) / h ** 2, (F(r + h) - F(r - h)) / (2 * h * r)
            assert rr > 0 > tt and rr + RATIO * tt >= -1e-3 * abs(rr)       # the smallest value of A : D^2 phi
    CURVES[RATIO] = F
TOPS = {k: F(0) for k, F in CURVES.items()}
assert abs(TOPS[1] - 984.857) < 0.05 and 9.0e4 < TOPS[2] < 9.2e4

ALT = ("Two falling curves over the radius from 0 to 2.83 on a logarithmic scale. One starts near 1000 and one near "
       "90000. Both pass through height 2 at the radius 2.12 and fall to 0 at the radius 2.83. A dashed "
       "vertical line at 1/4 shows where the curves change their formula.")


@figure("n11-eks-barrier", size=(FULL * 0.85, 2.3), aspect="auto", alt=ALT)
def draw(c):
    lg = math.log10
    c.axes(0, 3, -1, 5.2, xlabel="|x|", ylabel=r"\varphi", origin=(0, -1), xticks=[0.25, FAR, END],
           xticklabels=[r"\frac14", r"\frac{3}{\sqrt2}", r"2 \sqrt2"], yticks=[-1, 0, lg(2), 1, 2, 3, 4, 5],
           yticklabels=["0.1", "1", "", "10", "10^2", "10^3", "10^4", "10^5"], over=0.15)
    c.segment((0.25, -1), (0.25, 5.1), color="muted", width=0.6, dash="dashed")
    c.segment((FAR, -1), (FAR, lg(2)), color="muted", width=0.6, dash="dashed")
    c.segment((0, lg(2)), (FAR, lg(2)), color="muted", width=0.6, dash="dashed")
    c.label((1.5, lg(2)), r"\varphi = 2", pos="below", size="footnotesize")
    for k, colour in ((1, "ink"), (2, "accent")):
        f = CURVES[k]
        c.path([(r, lg(f(r))) for r in (END * i / 1200 for i in range(1200)) if f(r) >= 0.1], color=colour, width=1.4)
        c.label((0.75, lg(f(0.75))), f"a_1/a_0 = {k}", pos="above right" if k == 2 else "below", size="footnotesize",
                color=colour, gap=4 if k == 2 else 7)
