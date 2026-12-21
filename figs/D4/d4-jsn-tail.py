"""D4, Chapter 9, fig:jsn-tail. Bounds on log_10 P(omega(G(200, 1/2)) < k) against k.

The method: for n = 200 and k = 5, ..., 12 the program computes mu = f(k) = C(n, k) 2^(-C(k, 2)) and
Delta = mu^2 (h(2) + ... + h(k - 1)), with h(i) = C(k, i) C(n - k, k - i) 2^(C(i, 2)) / C(n, k), as in the proof
of lem:smm-clique-variance. The upper curve of Janson is the least of 1, e^(-mu + Delta/2) and, when
Delta >= mu, e^(-mu^2/(2 Delta)). The upper curve of the second moment is 1/mu + Delta/mu^2, from
prop:smm-variance-indicators. The open dots are Harris's lower bound (1 - 2^(-C(k, 2)))^C(n, k), drawn where they
fit on the scale. The program computes in floating point with exact binomial coefficients, and it checks the numbers
of the caption.
"""

import math

from mhb.figlib import WIDE, figure, style

N, KS = 200, range(5, 13)
LN10 = math.log(10)


def mu_delta(k):
    mu = math.comb(N, k) / 2 ** math.comb(k, 2)
    s = sum(math.comb(k, i) * math.comb(N - k, k - i) * 2 ** math.comb(i, 2) for i in range(2, k)) / math.comb(N, k)
    return mu, mu * mu * s


def janson_log10(k):
    mu, delta = mu_delta(k)
    best = min(0.0, -mu + delta / 2)
    if delta >= mu:
        best = min(best, -mu * mu / (2 * delta))
    return best / LN10


def second_log10(k):
    mu, delta = mu_delta(k)
    return math.log10(min(1.0, 1 / mu + delta / mu ** 2))


def harris_log10(k):
    return math.comb(N, k) * math.log1p(-(2.0 ** -math.comb(k, 2))) / LN10


J = {k: janson_log10(k) for k in KS}
S = {k: second_log10(k) for k in KS}
H = {k: harris_log10(k) for k in KS}
K0 = max(k for k in range(1, N) if math.comb(N, k) >= 2 ** math.comb(k, 2))
assert K0 == 11 and all(H[k] <= J[k] <= S[k] <= 0 for k in KS)
assert f"{J[5]:.2f}" == "-21.25" and f"{J[8]:.2f}" == "-2.46" and f"{J[11]:.3f}" == "-0.193"
assert f"{S[5]:.2f}" == "-1.99" and f"{S[8]:.2f}" == "-1.05" and S[11] == S[12] == 0
assert f"{H[11]:.2f}" == "-4.67" and f"{H[12]:.3f}" == "-0.036" and H[10] < -22
assert all(mu_delta(k)[1] >= mu_delta(k)[0] for k in range(5, 11))

ALT = ("Two falling chains of dots joined by lines against k from 5 to 12, for log base 10 of an upper bound on the "
       f"probability that G(200, 1/2) has no clique of size k. Janson's bound falls from {J[12]:.3f} at k = 12 to "
       f"{J[5]:.2f} at k = 5, and the second moment bound only to {S[5]:.2f}. A dashed line marks k = 8 = k_0 - 3. Two "
       f"open dots give Harris's lower bound, {H[11]:.2f} at k = 11 and {H[12]:.3f} at k = 12.")


@figure("d4-jsn-tail", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def tail(c):
    # The k axis is at the bottom, so that its numbers do not sit on the curves near 0.
    c.axes(4.5, 12.5, -22.5, 0.5, xlabel="k", ylabel="", xticks=list(KS), yticks=[-20, -15, -10, -5, 0],
           origin=(4.5, -22.5), zero="")
    c.segment((4.5, 0), (12.5, 0), color="light", width=style.CTRL)
    c.segment((K0 - 3, -22.5), (K0 - 3, 0), color="light", width=style.CTRL, dash="dashed")
    for d, color in ((S, "series2"), (J, "series1")):
        c.polyline([(k, d[k]) for k in KS], color=color)
        for k in KS:
            c.point((k, d[k]), r=1.6, color=color)
    for k in KS:
        if H[k] >= -22:
            c.point((k, H[k]), r=1.8, color="ink", hollow=True)
    c.text((6.2, -15), "Janson", pos="right", size="footnotesize")
    c.text((5.2, -3.5), "second moment", pos="right", size="footnotesize")
