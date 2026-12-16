"""P2, Chapter 3, fig:pest-mean-median (08-pest-comparison.md). The efficiency of the median against the mean, t laws.

For a sample from the t law with nu degrees of freedom, centred at theta, the mean has the variance nu/((nu - 2) n)
when nu > 2, and the median has the asymptotic variance 1/(4 f(0)^2 n), with f(0) the density at the centre. The
ratio 4 f(0)^2 nu/(nu - 2) is the relative efficiency of the median to the mean. The dots are nu = 3, ..., 30; the
dashed line is the normal limit 2/pi. For nu = 1 and 2 the mean has an infinite variance and the ratio is infinite.
The program checks the ratio 1.62 at nu = 3, that it falls with nu and crosses 1 between nu = 4 and nu = 5, and that
it tends to 2/pi.
"""

import math

from mhb.figlib import FULL, figure, style


def f0(nu):
    return math.exp(math.lgamma((nu + 1) / 2) - math.lgamma(nu / 2)) / math.sqrt(nu * math.pi)


def eff(nu):
    return 4 * f0(nu) ** 2 * nu / (nu - 2)


NUS = range(3, 31)
E = [eff(v) for v in NUS]
assert abs(E[0] - 1.62) < 0.005
assert all(x > y for x, y in zip(E, E[1:]))
assert eff(4) > 1 > eff(5)
assert abs(eff(10 ** 6) - 2 / math.pi) < 1e-5

ALT = ("Dots of the relative efficiency against the degrees of freedom nu from 3 to 30. The first dot is at about "
       "1.62 for nu = 3; the dots fall, pass below 1 between nu = 4 and nu = 5, and approach a dashed horizontal line "
       "at 2 over pi, about 0.64. A solid line at 1 marks equal efficiency.")


@figure("p2-pest-mean-median", size=(FULL, 2.0), aspect="auto", alt=ALT)
def mean_median(a):
    K = 15  # nu is drawn at nu/K, so that both axes have units of the same size
    a.axes(0, 30 / K, 0, 1.8, xlabel=r"\nu", ylabel=r"\text{efficiency}", xticks=[v / K for v in (5, 10, 15, 20, 25, 30)],
           xticklabels=["5", "10", "15", "20", "25", "30"], yticks=[0.5, 1, 1.5], over=0.1, zero="0")
    a.segment((0, 1), (30 / K, 1), color="ink", width=style.CTRL)
    a.segment((0, 2 / math.pi), (30 / K, 2 / math.pi), color="muted", width=style.CTRL, dash="dashed")
    for v, e in zip(NUS, E):
        a.point((v / K, e), color="accent", r=1.4)
    a.label((30 / K, 2 / math.pi), r"2/\pi", pos="below left", color="muted", size="scriptsize")
    a.label((4 / K, eff(4)), r"\text{median better}", pos="right", size="scriptsize")
    a.label((24 / K, 1), r"\text{mean better}", pos="below", size="scriptsize")
