"""D9, Chapter 8, fig:shth-majority. The probability mu_p that the majority of n bits with bias p is 1, against p,
for n = 3, 11 and 101, with the dictator mu_p = p dotted.

The program checks the slopes 1.5, 2.707 and 8.039 at p = 1/2 and the windows 0.6084, 0.3646 and 0.1267 at
epsilon = 0.1, as quoted in Section 8.3.
"""

import math

from mhb.figlib import figure, style

SIZES = (3, 11, 101)


def mu(n, p):
    return sum(math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n // 2 + 1, n + 1))


def slope(n, p):
    m = (n - 1) // 2
    return n * math.comb(n - 1, m) * (p * (1 - p)) ** m


def root(n, t):
    lo, hi = 0.0, 1.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mu(n, mid) < t else (lo, mid)
    return lo


for n, s, w in zip(SIZES, (1.5, 2.707, 8.039), (0.6084, 0.3646, 0.1267)):
    assert abs(slope(n, 0.5) - s) < 0.0005
    assert abs((mu(n, 0.5 + 1e-6) - mu(n, 0.5 - 1e-6)) / 2e-6 - slope(n, 0.5)) < 1e-4
    assert abs(root(n, 0.9) - root(n, 0.1) - w) < 0.00005
    assert abs(mu(n, 0.5) - 0.5) < 1e-12

ALT = ("Three S-shaped curves against p from 0 to 1, all through the point (1/2, 1/2), and a dotted diagonal line for "
       "the dictator. The curve for 3 bits is the flattest and the curve for 101 bits is the steepest; near 0 and 1 "
       "each curve is flatter than the diagonal.")

GRID = [i / 400 for i in range(401)]


@figure("d9-shth-majority", size=(3.6, 2.5), aspect="auto", alt=ALT)
def majority(c):
    c.axes(0, 1, 0, 1, xlabel="p", ylabel=r"\mu_p", xticks=[0, 0.5, 1], yticks=[0, 0.5, 1], over=0.06)
    c.curve([(0, 0), (1, 1)], color="muted", width=style.CTRL, dash="dotted")
    for j, n in enumerate(SIZES):
        c.curve([(p, mu(n, p)) for p in GRID], color=f"series{j + 1}", width=style.VECTOR,
                dash=style.SERIES_DASH[j])
    for j, (n, y) in enumerate(zip(SIZES, (0.34, 0.22, 0.10))):
        c.label((0.74, y), rf"\mathrm{{Maj}}_{{{n}}}", pos="right", color=f"series{j + 1}", size="footnotesize")
