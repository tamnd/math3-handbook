"""D4, Chapter 9, fig:jsn-extended. The two forms of Janson's bound for the probability that G(100, p) has no copy
of K_4, on the scale of the natural logarithm.

The method: the program computes mu = C(n, 4) p^6 and Delta = C(n, 4) (6 C(n - 4, 2) p^11 + 4 (n - 4) p^9) for
n = 100. A copy that shares two vertices with a given copy shares one edge, and the pair holds 11 edges; a copy
that shares three vertices shares three edges, and the pair holds 9. The curves are -mu + Delta/2 (Janson),
-mu^2/(2 Delta) for Delta >= mu (the extended form), and C(n, 4) ln(1 - p^6) (Harris, a lower bound). The program
finds the point where Delta = mu by bisection and checks the numbers of the caption, and it checks the formula for
Delta against a count over the pairs of 4-sets of K_8.
"""

import math
from itertools import combinations

from mhb.figlib import WIDE, figure, style

N = 100
C4 = math.comb(N, 4)


def mu_delta(p, n=N):
    c = math.comb(n, 4)
    return c * p ** 6, c * (6 * math.comb(n - 4, 2) * p ** 11 + 4 * (n - 4) * p ** 9)


def by_count(p, n):
    sets = list(combinations(range(n), 4))
    d = 0.0
    for s in sets:
        for t in sets:
            i = len(set(s) & set(t))
            if s != t and i >= 2:
                d += p ** (12 - i * (i - 1) // 2)
    return d


assert abs(by_count(0.3, 8) - mu_delta(0.3, 8)[1]) < 1e-9

lo, hi = 0.05, 0.2
for _ in range(60):
    mid = (lo + hi) / 2
    m, d = mu_delta(mid)
    lo, hi = (mid, hi) if d < m else (lo, mid)
PSTAR = lo
assert f"{PSTAR:.4f}" == "0.1114"
M1, D1 = mu_delta(0.1)
M3, D3 = mu_delta(0.3)
assert (f"{M1:.2f}", f"{D1:.2f}", f"{-M1 + D1 / 2:.2f}") == ("3.92", "2.58", "-2.63")
assert (f"{M3:.0f}", f"{M3 * M3 / (2 * D3):.1f}") == ("2859", "18.6")
ZERO = min(i / 10000 for i in range(1000, 2000) if -mu_delta(i / 10000)[0] + mu_delta(i / 10000)[1] / 2 > 0)
assert f"{ZERO:.3f}" == "0.132"
LOW = min((-mu_delta(i / 100000)[0] + mu_delta(i / 100000)[1] / 2, i / 100000) for i in range(5000, 15000))
assert (f"{LOW[0]:.2f}", f"{LOW[1]:.3f}") == ("-3.95", "0.117")

YMIN = -20
ALT = ("Three curves of the logarithm of a bound against p from 0 to 0.3, with values from 0 down to -20. Janson's "
       "bound falls to about -3.95 near p = 0.117 and then rises above 0 at p = 0.132, where it says nothing. The "
       "extended bound starts at p = 0.1114, where Delta = mu, and falls to -18.6 at p = 0.3. The lower bound of "
       "Harris falls below -20 before p = 0.14.")


def clip(f, a, b):
    pts = []
    for i in range(301):
        x = a + (b - a) * i / 300
        y = f(x)
        if YMIN <= y <= 1:
            pts.append((100 * x, y))
    return pts


@figure("d4-jsn-extended", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def extended(c):
    # The x coordinate is 100 p, so that the arrows of the axes have their usual length.
    c.axes(0, 31, YMIN, 1, xlabel="", ylabel="", xticks=[10, 20, 30], xticklabels=["0.1", "0.2", "0.3"],
           yticks=[-20, -15, -10, -5])
    c.label((31.35, 0), "p", pos="right", gap=2)
    c.segment((100 * PSTAR, YMIN), (100 * PSTAR, 1), color="light", width=style.CTRL, dash="dashed")
    c.curve(clip(lambda p: C4 * math.log1p(-p ** 6), 0, 0.2), color="muted")
    c.curve(clip(lambda p: -mu_delta(p)[0] + mu_delta(p)[1] / 2, 0, 0.14), color="series1")
    c.curve(clip(lambda p: -mu_delta(p)[0] ** 2 / (2 * mu_delta(p)[1]), PSTAR, 0.3), color="series2")
    c.text((14, -3), "Janson", pos="right", size="footnotesize")
    c.text((24, -12.5), "extended", pos="above right", size="footnotesize")
    c.text((12.8, -18), "Harris", pos="left", size="footnotesize")
