"""T8, Chapter 6, fig:dbak-reduction. The reduction lemma for tau = log(phi)/log(10), c = 3, M = 100, q = 445.

The points are the distances from q(n tau + nu) to the nearest integer. The program checks with 60 places that all are in the
strip, that eps = 0.1519, and that the curve q A B^-n is below eps from n = 19 on.
"""

from decimal import Decimal as D, getcontext

from mhb.figlib import figure

getcontext().prec = 60
PHI = (1 + D(5).sqrt()) / 2
TAU = PHI.ln() / D(10).ln()
NU = (3 / D(5).sqrt()).ln() / D(10).ln()
M, Q, A = 100, 445, 2


def dist(x):
    return abs(x - x.to_integral_value())


LEVEL, HALF = dist(NU * Q), M * dist(TAU * Q)
EPS = LEVEL - HALF
PTS = [(n, float(dist(Q * (n * TAU + NU)))) for n in range(M + 1)]
assert all(LEVEL - HALF <= dist(Q * (n * TAU + NU)) <= LEVEL + HALF for n in range(M + 1))
assert abs(EPS - D("0.1519")) < D("0.0001")


def curve(n):
    return Q * A * PHI ** (-D(n))


assert [n for n in range(M + 1) if curve(n) >= EPS][-1] == 18

ALT = ("Axes with n from 0 to 100 and distances from 0 to 0.4. A shaded strip lies between 0.15 and 0.25, with a "
       "dashed middle line. A row of points rises slowly from the middle line to the upper edge of the strip. A "
       "curve falls steeply and is below the strip from n = 19 on.")


@figure("t8-dbak-reduction", size=(4.8, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.view(-9, 110, -0.055, 0.45)
    lo, mid, hi = float(EPS), float(LEVEL), float(LEVEL + HALF)
    c.region([(0, lo), (M, lo), (M, hi), (0, hi)], color="muted", k=0.8)
    c.segment((0, mid), (M, mid), color="ink", width=0.6, dash="dashed")
    c.axes(0, 103, 0, 0.4, xlabel="n", ylabel="", xticks=[19, 50, 100], yticks=[lo, 0.4], yticklabels=[r"\varepsilon", "0.4"], over=0)
    xs = [k / 4 for k in range(60, 4 * M + 1) if curve(k / 4) <= 0.4]
    c.path([(x, float(curve(x))) for x in xs], color="accent", width=1.1)
    for n, y in PTS:
        c.point((n, y), color="ink", r=0.9)
    c.segment((19, 0), (19, lo), color="muted", width=0.5, dash="dashed")
    c.label((21.5, 0.06), "qAB^{-n}", pos="right", color="accent", size="footnotesize")
    c.label((M, mid), r"\lVert\nu q\rVert", pos="right", color="ink", size="footnotesize")
