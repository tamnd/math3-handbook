"""T8, Chapter 10, fig:dsun-counts. The number of solutions of x + y = 1 in units for the first t primes, with two bounds.

The program lists the equations a + b = c with prime factors 2, 3, 5, 7 and c <= 10^6. This list already has all 63.
"""

from math import gcd, log10

from mhb.figlib import figure


def smooth(primes, bound):
    s = [1]
    for p in primes:
        t = []
        for x in s:
            while x <= bound:
                t.append(x)
                x *= p
        s = t
    return sorted(s)


def pairs(primes, bound):
    s = smooth(primes, bound)
    have = set(s)
    k = sum(1 for c in s for a in s if 2 * a <= c and gcd(a, c) == 1 and c - a in have)
    return 6 * (k - 1) + 3


P = [2, 3, 5, 7]
N = [pairs(P[:t], 10**6) for t in (1, 2, 3, 4)]
assert N == [3, 21, 99, 375]
EV = [3 * 7 ** (2 * t + 3) for t in (1, 2, 3, 4)]
BS = [2 ** (16 * t + 8) for t in (1, 2, 3, 4)]
assert all(n < e < b for n, e, b in zip(N, EV, BS))

ALT = ("A plot for t = 1, 2, 3, 4 with powers of ten on the vertical axis. The numbers 3, 21, 99 and 375 rise slowly. Evertse's bound "
       "rises from about 10^5 to 10^10, and the bound of Beukers and Schlickewei from about 10^7 to 10^22.")
ROWS = [(N, "series1"), (EV, "series2"), (BS, "muted")]


@figure("t8-dsun-counts", size=(4.8, 2.9), aspect="auto", alt=ALT)
def plot(c):
    c.view(0.25, 5.35, -2.4, 24)
    c.axes(0.6, 4.4, 0, 23, xlabel="t", ylabel="", xticks=[1, 2, 3, 4], yticks=[5, 10, 15, 20],
           yticklabels=["10^5", "10^{10}", "10^{15}", "10^{20}"], origin=(0.6, 0), zero="", over=0)
    for row, color in ROWS:
        pts = [(t, log10(v)) for t, v in enumerate(row, 1)]
        c.path(pts, color=color, width=0.9)
        for p in pts:
            c.point(p, color=color, r=1.9)
    for t, v in enumerate(N, 1):
        c.label((t, log10(v)), str(v), pos="above", size="footnotesize", color="series1")
    c.label((4.05, log10(EV[3])), r"3 \cdot 7^{2t+3}", pos="right", size="footnotesize", color="series2")
    c.label((4.05, log10(BS[3])), r"2^{16t+8}", pos="right", size="footnotesize", color="muted")
