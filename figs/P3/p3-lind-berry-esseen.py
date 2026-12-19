"""P3, Chapter 7, fig:lind-berry-esseen. The exact Kolmogorov distance of the binomial law from the normal law.

For S_n binomial with the parameters n and p, d_n = sup_x |P(S_n <= x) - Phi((x - np)/sqrt(npq))|, taken at the
atoms from both sides, as alg:lind-berry-esseen does. Panel (a) draws the distribution function of the standardized
binomial law with n = 100 and p = 0.1, against Phi (dashed), and marks the largest gap. Panel (b) draws sqrt(n) d_n
against log10 n for n = 10^1, 10^1.25, ..., 10^4, for p = 0.1 (dots) and p = 0.5 (circles), with the bounds
0.4748 rho/sigma^3 of Shevtsova (dashed), where rho/sigma^3 = (p^2 + q^2)/sqrt(pq). The program checks the values of
the table of ex:lind-binomial-error.
"""

import math

from mhb.figlib import FULL, figure


def Phi(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def law(n, p):
    return [math.exp(math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * math.log(p)
                     + (n - k) * math.log(1 - p)) for k in range(n + 1)]


def distance(n, p):
    m, s = n * p, math.sqrt(n * p * (1 - p))
    f, best, where = 0.0, 0.0, None
    for k, q in enumerate(law(n, p)):
        z = Phi((k - m) / s)
        for v in (f, f + q):
            if abs(v - z) > best:
                best, where = abs(v - z), ((k - m) / s, v, z)
        f += q
    return best, where


def ratio(p):
    return (p * p + (1 - p) ** 2) / math.sqrt(p * (1 - p))


assert round(ratio(0.1), 4) == 2.7333 and ratio(0.5) == 1
assert [round(distance(n, 0.1)[0], 5) for n in (10, 100, 1000, 10**4)] == [0.2361, 0.08316, 0.0266, 0.00842]
assert [round(math.sqrt(n) * distance(n, 0.5)[0], 4) for n in (10, 100, 1000, 10**4)] == [0.3891, 0.3979, 0.3988,
                                                                                          0.3989]
LOGS = [1 + j / 4 for j in range(13)]
ROOT = {p: [math.sqrt(round(10**lg)) * distance(round(10**lg), p)[0] for lg in LOGS] for p in (0.1, 0.5)}
assert all(r < 0.4748 * ratio(p) for p in ROOT for r in ROOT[p])

M, S = 10.0, 3.0
ATOMS = law(100, 0.1)
GAP = distance(100, 0.1)[1]


def steps(x0=-3.5, x1=3.5):
    pts, f = [], 0.0
    for k, q in enumerate(ATOMS):
        x = (k - M) / S
        if x > x1:
            break
        if x >= x0:
            pts += [(x, f), (x, f + q)]
        f += q
    return [(x0, 0.0)] + pts + [(x1, pts[-1][1])]


ALT = ("Two panels. (a) A staircase with steps a third apart against a dashed S-shaped curve over -3.5 to 3.5, with "
       "the largest vertical gap marked at a jump just below 0. (b) Two rows of points against log10 n from 1 to 4: "
       "the row for p = 0.1 rises from 0.75 to 0.84, below a dashed line at 1.30, and the row for p = 0.5 stays near "
       "0.4, below a dashed line at 0.47.")


@figure("p3-lind-berry-esseen", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def berry_esseen(a, b):
    a.axes(-3.5, 3.5, 0, 1.05, xlabel="x", ylabel="", xticks=[-2, 0, 2], yticks=[0.5, 1], origin=(-3.5, 0),
           over=0.05)
    a.function(Phi, -3.5, 3.5, n=301, color="ink", width=0.7, dash="dashed")
    a.polyline(steps(), color="series1", width=0.8)
    x, v, z = GAP
    a.segment((x, v), (x, z), color="series2", width=1.6)
    a.label((x, (v + z) / 2), r"0.083", pos="left", size="footnotesize", color="series2")
    a.caption = r"$n = 100$, $p = 0.1$"
    b.axes(0.8, 4.2, 0, 1.45, xlabel=r"\log_{10} n", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.4, 0.8, 1.2],
           origin=(0.8, 0), over=0.05)
    for p, col, hollow in ((0.1, "series1", False), (0.5, "series2", True)):
        bound = 0.4748 * ratio(p)
        b.segment((0.8, bound), (4.2, bound), color=col, dash="dashed")
        for lg, r in zip(LOGS, ROOT[p]):
            b.point((lg, r), color=col, r=1.2, hollow=hollow)
    b.label((2.5, 0.4748 * ratio(0.1)), r"p = 0.1", pos="above", size="footnotesize", color="series1")
    b.label((2.5, 0.4748), r"p = 0.5", pos="above", size="footnotesize", color="series2")
    b.caption = r"$\sqrt{n} \, d_n$"
