"""D15, Chapter 7, fig:dimr-chi-square. The tails of Y ~ chi^2(100) against the bounds of lem:dimr-chi-square, as
log10 values, for 0 < eps <= 0.6.

For even k, P(Y >= y) = P(N < k/2) and P(Y <= y) = P(N >= k/2) with N ~ Poisson(y/2); the program sums the Poisson
terms in log space. It checks that each bound lies above its exact tail, that e^{-50 D} lies above both bounds, and
the values of the text at eps = 1/2: P(Y >= 150) = 9.039e-4, ((3/2)e^{-1/2})^50 = 8.855e-3, e^{-50/12} = 0.0155,
P(Y <= 50) = 6.953e-6 and ((1/2)e^{1/2})^50 = 6.395e-5.
"""

import math

from mhb.figlib import figure, style

K = 100


def logpois(j, lam):
    return j * math.log(lam) - lam - math.lgamma(j + 1)


def logsum(ts):
    m = max(ts)
    return m + math.log(sum(math.exp(t - m) for t in ts))


def upper(y):
    return math.exp(logsum([logpois(j, y / 2) for j in range(K // 2)]))


def lower(y):
    return math.exp(logsum([logpois(j, y / 2) for j in range(K // 2, K // 2 + 2000)]))


def D(e):
    return e * e / 2 - e ** 3 / 3


assert math.isclose(upper(150), 9.039e-4, rel_tol=1e-3)
assert math.isclose(1.5 ** 50 * math.exp(-25), 8.855e-3, rel_tol=1e-3)
assert math.isclose(math.exp(-50 / 12), 0.0155, rel_tol=3e-3)
assert math.isclose(lower(50), 6.953e-6, rel_tol=1e-3)
assert math.isclose(0.5 ** 50 * math.exp(25), 6.395e-5, rel_tol=1e-3)
assert math.isclose(upper(100) + lower(100), 1, rel_tol=1e-12)

ES = [0.6 * i / 120 for i in range(1, 121)]
L10 = math.log(10)
UP = [(e, math.log10(upper(K * (1 + e)))) for e in ES]
LO = [(e, math.log10(lower(K * (1 - e)))) for e in ES]
BU = [(e, 50 * (math.log1p(e) - e) / L10) for e in ES]
BL = [(e, 50 * (math.log1p(-e) + e) / L10) for e in ES]
BD = [(e, -50 * D(e) / L10) for e in ES]
for i in range(len(ES)):
    assert UP[i][1] < BU[i][1] <= BD[i][1] + 1e-12 and LO[i][1] < BL[i][1] <= BD[i][1] + 1e-12
assert min(p[1] for p in LO) > -9
assert -4.0 < UP[-1][1] < -3.8 and -8.0 < LO[-1][1] < -7.8

ALT = ("A plot of log10 of tail probabilities of a chi-squared variable with 100 degrees of freedom against epsilon "
       "from 0 to 0.6. Two solid curves show the exact upper tail, which falls to about 10 to the minus 4 at 0.6, "
       "and the exact lower tail, which falls faster, to about 10 to the minus 8. Two dashed curves of the same "
       "colours lie above them and show the bounds of the lemma. A dotted black curve lies above all the others and "
       "shows e to the minus 50 D. A legend in the lower left names the five curves, each with a short line in its "
       "own colour and dash.")

LEG = [(r"\mathbb{P}(Y \ge (1+\varepsilon)100)", "series1", "solid"),
       (r"\mathbb{P}(Y \le (1-\varepsilon)100)", "series2", "solid"),
       (r"((1+\varepsilon)e^{-\varepsilon})^{50}", "series1", "dashed"),
       (r"((1-\varepsilon)e^{\varepsilon})^{50}", "series2", "dashed"), (r"e^{-50D}", "ink", "dotted")]


@figure("d15-dimr-chi-square", size=(4.55, 2.9), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 0.6, -9, 0, xlabel=r"\varepsilon", ylabel="", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6],
           xticklabels=["0", "0.1", "0.2", "0.3", "0.4", "0.5", "0.6"], yticks=[-8, -6, -4, -2, 0],
           yticklabels=["10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1"], origin=(0, -9), zero="", over=0.02)
    c.curve(UP, color="series1", width=style.CURVE)
    c.curve(LO, color="series2", width=style.CURVE)
    c.curve(BU, color="series1", width=style.VECTOR, dash="dashed")
    c.curve(BL, color="series2", width=style.VECTOR, dash="dashed")
    c.curve(BD, color="ink", width=style.VECTOR, dash="dotted")
    for j, (name, col, dash) in enumerate(LEG):
        y = -5.0 - 0.8 * j
        wd = style.CURVE if dash == "solid" else style.VECTOR
        c.segment((0.02, y), (0.06, y), color=col, width=wd, dash=dash)
        c.label((0.065, y), name, pos="right", size="footnotesize", gap=1.0)
