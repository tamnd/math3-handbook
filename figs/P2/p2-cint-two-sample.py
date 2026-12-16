"""P2, Chapter 5, fig:cint-two-sample (03-cint-two-samples.md). Ana's batteries and two intervals for mu1 - mu2.

The battery hours are simulated, as the text says: brand A has 8 values and brand B has 10. The program recomputes
the means 19.825 and 17.580, the pooled interval [0.59, 3.90] with t_{16,0.025} = 2.1199, and the Welch interval
[0.46, 4.03] with nu = 11.7 degrees of freedom. The t points come from a numerical t distribution function and
bisection, and the program asserts them.
"""

import math

from mhb.figlib import FULL, figure, style

A = [18.4, 20.5, 16.2, 22.8, 21.3, 19.4, 19.4, 20.6]
B = [16.7, 16.8, 19.7, 19.0, 17.3, 17.2, 18.0, 15.7, 16.3, 19.1]
m, n = len(A), len(B)
ma, mb = sum(A) / m, sum(B) / n
va = sum((x - ma) ** 2 for x in A) / (m - 1)
vb = sum((x - mb) ** 2 for x in B) / (n - 1)


def tcdf(t, k, steps=4000):
    c = math.exp(math.lgamma((k + 1) / 2) - math.lgamma(k / 2)) / math.sqrt(k * math.pi)
    h = t / steps
    return 0.5 + sum(c * (1 + ((i + 0.5) * h) ** 2 / k) ** (-(k + 1) / 2) for i in range(steps)) * h


def upper(alpha, k):
    lo, hi = 0.0, 10.0
    for _ in range(50):
        mid = (lo + hi) / 2
        if 1 - tcdf(mid, k) > alpha:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


D = ma - mb
sp2 = ((m - 1) * va + (n - 1) * vb) / (m + n - 2)
t16 = upper(0.025, m + n - 2)
hp = t16 * math.sqrt(sp2 * (1 / m + 1 / n))
wa, wb = va / m, vb / n
nu = (wa + wb) ** 2 / (wa ** 2 / (m - 1) + wb ** 2 / (n - 1))
tw = upper(0.025, nu)
hw = tw * math.sqrt(wa + wb)
assert abs(ma - 19.825) < 1e-9 and abs(mb - 17.58) < 1e-9
assert abs(t16 - 2.1199) < 1e-3 and abs(nu - 11.7) < 0.05 and abs(tw - 2.185) < 2e-3
assert (round(D - hp, 2), round(D + hp, 2)) == (0.59, 3.90)
assert (round(D - hw, 2), round(D + hw, 2)) == (0.46, 4.03)

ALT = ("Top: two rows of dots for battery hours between 15 and 23, brand A above with mean 19.8 and brand B below "
       "with mean 17.6, each mean marked by a short vertical bar. Bottom: two horizontal intervals for the difference "
       "of the means on an axis from minus 1 to 5, the pooled one from 0.59 to 3.90 and Welch's from 0.46 to 4.03, "
       "with the estimate 2.245 marked and a vertical line at 0.")


@figure("p2-cint-two-sample", size=(FULL, 2.6), panels=2, cols=1, share=False, aspect="auto", alt=ALT)
def two_sample(a, b):
    a.axes(15, 23.5, 0, 3, xlabel=r"\text{hours}", ylabel="", xticks=[15, 17, 19, 21, 23], yticks=(), origin=(15, 0),
           zero="", over=0.3)
    for y, data, mean, name in ((2, A, ma, "A"), (1, B, mb, "B")):
        seen = {}
        for x in data:
            k = seen.get(x, 0)
            seen[x] = k + 1
            a.point((x, y + 0.25 * k), color="accent" if name == "A" else "ink", r=1.6)
        a.segment((mean, y - 0.35), (mean, y + 0.35), color="ink", width=style.CURVE)
        a.label((23.2, y), name, pos="right", size="footnotesize")
    b.axes(-1, 5, 0, 3, xlabel=r"\mu_1 - \mu_2", ylabel="", xticks=[-1, 0, 1, 2, 3, 4, 5], yticks=(),
           origin=(-1, 0), zero="", over=0.3)
    b.segment((0, 0), (0, 3), color="muted", width=style.CONSTR, dash="dashed")
    b.segment((D - hp, 2), (D + hp, 2), color="accent", width=2.0)
    b.segment((D - hw, 1), (D + hw, 1), color="ink", width=style.CURVE)
    for y in (2, 1):
        b.point((D, y), color="ink")
    b.label((D + hp, 2), "pooled", pos="right", size="footnotesize", math=False)
    b.label((D + hw, 1), "Welch", pos="right", size="footnotesize", math=False)
