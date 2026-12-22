"""D5, Chapter 3, fig:hgol-perfect. The parameters (n, d) of the perfect codes with 2 <= n <= 100 and at least two words.

The list is that of thm:hgol-perfect-classification, for q = 2, 3, 4, 5, 7, 8, 9 and without the whole spaces: the
binary repetition codes of odd length with d = n, the Hamming codes with n = (q^r - 1)/(q - 1), r >= 2 and d = 3, and the
two Golay codes. The program checks q^k V_q(n, t) = q^n for each of them. The horizontal axis is the logarithm of n to
the base 10, with the ticks written as n.
"""

from math import comb, log10

from mhb.figlib import FULL, figure

QS = (2, 3, 4, 5, 7, 8, 9)


def ball(q, n, t):
    return sum(comb(n, i) * (q - 1) ** i for i in range(t + 1))


HAMMING = sorted({((q**r - 1) // (q - 1), q, r) for q in QS for r in range(2, 8) if (q**r - 1) // (q - 1) <= 100})
assert all(ball(q, n, 1) == q**r for n, q, r in HAMMING)
REPETITION = range(3, 101, 2)
assert all(2 * ball(2, n, n // 2) == 2**n for n in REPETITION)
assert 2**12 * ball(2, 23, 3) == 2**23 and 3**6 * ball(3, 11, 2) == 3**11
YMAX = 12

ALT = ("A plot of the minimum distance d from 0 to 12 against the length n from 2 to 100 on a logarithmic scale. The "
       "repetition codes of length 3, 5, 7, 9 and 11 lie on the rising curve d = n. Eighteen hollow points on "
       "the line d = 3 are the Hamming codes. Two larger points stand apart: the ternary Golay code at n = 11, d = 5 "
       "and the binary Golay code at n = 23, d = 7.")


@figure("d5-hgol-perfect", size=(FULL, 2.7), aspect="auto", alt=ALT)
def perfect(c):
    ticks = [2, 3, 5, 7, 11, 23, 50, 100]
    c.axes(log10(2), 2, 0, YMAX, xlabel="n", ylabel="d", origin=(log10(2), 0), xticks=[log10(t) for t in ticks],
           xticklabels=[str(t) for t in ticks], yticks=[1, 3, 5, 7, 9, 11], over=0.03, zero="")
    c.curve([(log10(2 + k / 20), 2 + k / 20) for k in range(201)], color="muted", width=0.8)
    for n in REPETITION:
        if n <= YMAX:
            c.point((log10(n), n), color="ink", r=2.2)
    for n in sorted({n for n, _, _ in HAMMING}):
        c.point((log10(n), 3), color="ink", hollow=True, r=2.8)
    c.point((log10(11), 5), color="accent", r=3.4)
    c.point((log10(23), 7), color="accent", r=3.4)
    c.text((log10(11), 5), "ternary Golay code", pos="right", size="footnotesize", color="accent", gap=6)
    c.text((log10(23), 7), "binary Golay code", pos="right", size="footnotesize", color="accent", gap=6)
    c.text((log10(30), 3.3), "Hamming codes", pos="above", size="footnotesize", color="ink")
    c.text((log10(6.4), 9), "repetition codes", pos="left", size="footnotesize")
