"""P2, Chapter 4, fig:mle-asymptotic (06-mle-asymptotic.md). The exact law of sqrt(n)(lambda hat - lambda) against N(0, 1).

For an exponential sample with rate lambda = 1 and n = 50, lambda hat = n/G with G ~ Gamma(50, 1). The bars give the
exact probabilities of bins of width 0.5 for Z = sqrt(n)(lambda hat - 1), divided by 0.5, from the gamma distribution
function (no simulation). The limit is N(0, 1/I) = N(0, 1). The program asserts that the bins hold almost all the
mass, that Z is skewed to the right, and that the exact mean of lambda hat is n/(n - 1).
"""

import math

from mhb.figlib import FULL, figure, style

N = 50
RT = math.sqrt(N)


def gamma_cdf(g):
    """P(G <= g) for G ~ Gamma(N, 1), N an integer: 1 - e^-g sum_{k < N} g^k/k!."""
    if g <= 0:
        return 0.0
    if g == math.inf:
        return 1.0
    s = sum(math.exp(-g + k * math.log(g) - math.lgamma(k + 1)) for k in range(N))
    return 1 - s


def prob(a, b):
    """P(a < Z <= b) with Z = sqrt(n)(n/G - 1), a decreasing function of G."""
    def g(z):
        return N / (1 + z / RT) if 1 + z / RT > 0 else math.inf
    return gamma_cdf(g(a)) - (gamma_cdf(g(b)) if g(b) < math.inf else 1.0)


EDGES = [-3 + 0.5 * k for k in range(15)]
BARS = [(a, b, prob(a, b) / 0.5) for a, b in zip(EDGES, EDGES[1:])]
assert abs(sum(h * 0.5 for _, _, h in BARS) - 1) < 3e-3
assert prob(0, 4) > prob(-4, 0)            # more mass to the right of 0
right, left = prob(1.5, 10), prob(-7, -1.5)
assert right > left


def phi(z):
    return math.exp(-z * z / 2) / math.sqrt(2 * math.pi)


# the exact mean of lambda hat = n E(1/G) = n/(n - 1)
mean = sum(N / g * math.exp((N - 1) * math.log(g) - g - math.lgamma(N)) * 0.01 for g in
           [0.005 + 0.01 * k for k in range(20000)])
assert abs(mean - N / (N - 1)) < 1e-4

ALT = ("A histogram of the exact law of the square root of n times lambda hat minus lambda, for n equal to 50, with "
       "bins of width 0.5 from minus 3 to 4. A normal density curve with mean 0 and variance 1 lies over it. The "
       "bars follow the curve, a little higher in the right tail and lower in the left tail.")


@figure("p2-mle-asymptotic", size=(FULL, 2.0), aspect="auto", alt=ALT)
def asymptotic(a):
    a.axes(-3, 4, 0, 0.45, xlabel="z", ylabel="", xticks=[-3, -2, -1, 0, 1, 2, 3, 4], yticks=[0.1, 0.2, 0.3, 0.4],
           origin=(-3, 0), over=0.15, zero="")
    for x0, x1, hgt in BARS:
        a.region([(x0, 0), (x1, 0), (x1, hgt), (x0, hgt)], color="accent", k=0.7, edge="accent", width=style.CTRL)
    a.function(phi, -3, 4, color="ink", width=style.CURVE)
    a.label((1.2, phi(1.2)), r"\varphi(z)", pos="above right", size="scriptsize")
