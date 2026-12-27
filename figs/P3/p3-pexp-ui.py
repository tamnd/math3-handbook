"""P3, Chapter 2, fig:pexp-ui. The largest tail mean sup_n E[|X_n| 1{|X_n| > K}] of three families, against K.

The exact values: for the spikes X_n = n 1{U < 1/n} the tail mean of X_n at K is 1 when n > K, so the supremum is 1
for every K and the family is not uniformly integrable. For X_n = sqrt(n) 1{U < 1/n} the tail mean is 1/sqrt(n) when
sqrt(n) > K, so the supremum is 1/sqrt(m) with m = floor(K^2) + 1, about 1/K. For one exponential variable of mean 1
the tail mean is (K + 1) e^{-K}. The dots are the estimates of P3/integrability (TestUniformIntegrability: 200 000
draws for each n = 1, 2, 4, ..., 1024) at K = 1, 4, 16. The second curve takes the supremum over these n, as the
simulation does, so it is a staircase near the curve 1/sqrt(m). The program checks the exact values at the dots.
"""

import math

from mhb.figlib import FULL, figure


def sqrt_spike(k):
    return 1 / math.sqrt(math.floor(k * k) + 1)


def sqrt_spike_pow2(k):
    """The supremum over n = 1, 2, 4, ..., 1024 only, the n of the simulation."""
    return max((1 / math.sqrt(2 ** j) for j in range(11) if math.sqrt(2 ** j) > k), default=0.0)


# the simulated suprema over n = 1, 2, 4, ..., 1024 at K = 1, 4, 16, and the exact suprema over the same n
SIM = {"spike": [1.019, 1.019, 1.019], "sqrt": [0.706, 0.176, 0.045]}
KS = [1, 4, 16]
exact_sqrt_pow2 = [max((1 / math.sqrt(2 ** j) for j in range(11) if math.sqrt(2 ** j) > k), default=0) for k in KS]
assert all(abs(s - e) < 0.03 for s, e in zip(SIM["sqrt"], exact_sqrt_pow2))
assert all(abs(s - 1) < 0.03 for s in SIM["spike"])
assert abs(sqrt_spike(4) - 1 / math.sqrt(17)) < 1e-12

ALT = ("Three curves against K from 0 to 16. A flat line at height 1 for the spikes n 1{U < 1/n}. A staircase that "
       "falls like 1/K for the spikes sqrt(n) 1{U < 1/n}. A curve that falls fast to 0 for one exponential variable. "
       "Dots from a simulation sit on the first two curves at K = 1, 4 and 16.")


@figure("p3-pexp-ui", size=(4.2, 2.3), aspect="auto", alt=ALT)
def ui(c):
    c.axes(0, 16.5, 0, 1.2, xlabel="K", ylabel="", xticks=[1, 4, 8, 12, 16], yticks=[0.5, 1], origin=(0, 0),
           over=0.1)
    ks = [i / 50 for i in range(16 * 50 + 1)]
    c.curve([(0, 1), (16, 1)], color="series1")
    c.curve([(k, sqrt_spike_pow2(k)) for k in ks], color="series2")
    c.curve([(k, (k + 1) * math.exp(-k)) for k in ks], color="series3")
    for k, s, t in zip(KS, SIM["spike"], SIM["sqrt"]):
        c.point((k, s), color="series1", r=1.4)
        c.point((k, t), color="series2", r=1.4)
    c.text((11, 1.0), r"$n\,\mathbf{1}\{U < 1/n\}$", pos="above", size="footnotesize", color="series1")
    c.text((7, 0.16), r"$\sqrt{n}\,\mathbf{1}\{U < 1/n\}$", pos="above right", size="footnotesize",
           color="series2")
    c.text((1.5, 0.07), "exponential", size="footnotesize", color="series3")
