"""D5, Chapter 10, fig:macw-dual-pair. The weight distributions of the simplex code and the Hamming code of length 15.

The program builds both codes from the check matrix whose columns are the numbers 1 to 15, counts all weights, and checks
that the MacWilliams transform of the first list is the second one.
"""

from math import comb

from mhb.figlib import FULL, figure

N = 15
SIMPLEX = [sum(bin(a & j).count("1") % 2 << (j - 1) for j in range(1, 16)) for a in range(16)]
HAMMING = [w for w in range(1 << N) if all(bin(w & s).count("1") % 2 == 0 for s in SIMPLEX)]
A = [sum(bin(w).count("1") == i for w in SIMPLEX) for i in range(N + 1)]
B = [sum(bin(w).count("1") == i for w in HAMMING) for i in range(N + 1)]
assert A == [1, 0, 0, 0, 0, 0, 0, 0, 15, 0, 0, 0, 0, 0, 0, 0]
assert B == [1, 0, 0, 35, 105, 168, 280, 435, 435, 280, 168, 105, 35, 0, 0, 1] and sum(B) == 2048


def kraw(k, i):
    return sum((-1) ** j * comb(i, j) * comb(N - i, k - j) for j in range(k + 1))


assert [sum(A[i] * kraw(k, i) for i in range(N + 1)) for k in range(N + 1)] == [16 * b for b in B]

ALT = ("Two bar charts over the weights 0 to 15. Left, the simplex code: a bar of height 1 at 0 and a bar of height 15 at "
       "8. Right, the Hamming code: 1 at 0, 35 at 3, 105 at 4, 168 at 5, 280 at 6, 435 at 7 and 8, 280 at 9, 168 at 10, "
       "105 at 11, 35 at 12 and 1 at 15.")


@figure("d5-macw-dual-pair", size=(FULL, 2.3), aspect="auto", panels=2, share=False, ratios=(1, 1.5), alt=ALT)
def pair(a, b):
    for c, dist, name in ((a, A, "simplex code, 16 words"), (b, B, "Hamming code, 2048 words")):
        top = max(dist)
        c.segment((-0.8, 0), (15.8, 0), color="muted", width=0.6)
        for w, x in enumerate(dist):
            if x:
                h = x / top
                c.polygon([(w - 0.36, 0), (w + 0.36, 0), (w + 0.36, h), (w - 0.36, h)], color="accent", width=0.6,
                          fill="accent")
                c.label((w, h), str(x), pos="above", size="scriptsize", gap=2)
            if c is b or w in (0, 4, 8, 12, 15):
                c.label((w, 0), str(w), pos="below", size="scriptsize", color="muted", gap=2)
        c.caption = name
