"""P2, Chapter 5, fig:cint-coverage (04-cint-proportion.md). Exact coverage of three intervals for p, n = 30.

The coverage at p is the sum of the binomial probabilities of the counts k whose interval contains p
(alg:cint-coverage), at the 981 points p = 0.010, 0.011, ..., 0.990. The Clopper-Pearson limits are found by
bisection on exact binomial sums. The program asserts the mean coverages 0.889 (Wald), 0.953 (Wilson) and
0.973 (Clopper-Pearson), and the minimum 0.954 of the last, the numbers of the text.
"""

import math

from mhb.figlib import FULL, figure, style

N, Z = 30, 1.959963984540054


def cdf(k, p):
    return sum(math.comb(N, j) * p ** j * (1 - p) ** (N - j) for j in range(k + 1))


def bisect(f, lo=0.0, hi=1.0):
    """The root of a decreasing f on [lo, hi]."""
    for _ in range(50):
        mid = (lo + hi) / 2
        if f(mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def wald(k):
    ph = k / N
    h = Z * math.sqrt(ph * (1 - ph) / N)
    return ph - h, ph + h


def wilson(k):
    ph = k / N
    d = 1 + Z * Z / N
    c = (ph + Z * Z / (2 * N)) / d
    h = Z / d * math.sqrt(ph * (1 - ph) / N + Z * Z / (4 * N * N))
    return c - h, c + h


def clopper(k):
    lo = 0.0 if k == 0 else bisect(lambda p: 0.025 - (1 - cdf(k - 1, p)))
    hi = 1.0 if k == N else bisect(lambda p: cdf(k, p) - 0.025)
    return lo, hi


METHODS = {name: [f(k) for k in range(N + 1)] for name, f in (("wald", wald), ("wilson", wilson),
                                                                ("cp", clopper))}
PS = [0.01 + 0.001 * i for i in range(981)]


def coverage(ints, p):
    pk = (1 - p) ** N
    c = 0.0
    for k in range(N + 1):
        lo, hi = ints[k]
        if lo <= p <= hi:
            c += pk
        pk *= (N - k) / (k + 1) * p / (1 - p)
    return c


COV = {name: [coverage(ints, p) for p in PS] for name, ints in METHODS.items()}
MEAN = {name: sum(v) / len(v) for name, v in COV.items()}
assert round(MEAN["wald"], 3) == 0.889 and round(MEAN["wilson"], 3) == 0.953 and round(MEAN["cp"], 3) == 0.973
assert round(min(COV["cp"]), 3) == 0.954

ALT = ("Three jagged curves of coverage against p from 0 to 1, with a dashed line at 0.95. The Wald curve drops far "
       "below 0.95 near both ends, under 0.7, where the picture ends. The Wilson curve stays close to 0.95. The "
       "Clopper-Pearson curve stays above 0.95 everywhere.")


@figure("p2-cint-coverage", size=(FULL, 2.4), aspect="auto", alt=ALT)
def coverage_fig(a):
    a.axes(0, 1, 0.7, 1.0, xlabel="p", ylabel="", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[0.7, 0.8, 0.9, 0.95, 1],
           origin=(0, 0.7), zero="", over=0.03)
    a.segment((0, 0.95), (1, 0.95), color="muted", width=style.CONSTR, dash="dashed")
    for name, col, w, dash in (("cp", "muted", style.VECTOR, "solid"), ("wilson", "ink", style.VECTOR, "solid"),
                               ("wald", "accent", style.VECTOR, "solid")):
        pts = [(p, max(c, 0.7)) for p, c in zip(PS, COV[name])]
        a.path(pts, color=col, width=w, dash=dash)
    for y, name, col in ((0.83, "Clopper-Pearson", "muted"), (0.79, "Wilson", "ink"), (0.75, "Wald", "accent")):
        a.segment((0.38, y), (0.45, y), color=col, width=style.CURVE)
        a.label((0.46, y), name, pos="right", size="footnotesize", color=col, math=False)
