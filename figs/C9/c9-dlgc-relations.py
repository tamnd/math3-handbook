"""C9, Chapter 6, fig:dlgc-relations. The powers of 7 modulo 2039 that are smooth over the primes 2, 3, 5 and 7.

The program computes 7^k mod 2039 for k = 1, ..., 2037 and factors each value over the factor base. It asserts that
188 of the values are smooth, that the first relation with a prime other than 7 is k = 232 (1944 = 2^3 3^5),
that k = 312 (1620 = 2^2 3^4 5) is the first relation with the prime 5, and that the relations k = 232, k = 276
(243 = 3^5) and k = 312 with 7^1 = 7 give the logarithms 1344, 1278, 664 and 1 of 2, 3, 5 and 7.
"""

from mhb.figlib import figure

P, R = 2039, 7
BASE = (2, 3, 5, 7)


def smooth(y):
    e = []
    for b in BASE:
        n = 0
        while y % b == 0:
            y, n = y // b, n + 1
        e.append(n)
    return e if y == 1 else None


VALS = [(k, pow(R, k, P)) for k in range(1, P - 1)]
SMOOTH = [(k, y) for k, y in VALS if smooth(y)]
assert len(SMOOTH) == 188
USED = [(232, 1944), (276, 243), (312, 1620)]
assert all(u in SMOOTH for u in USED)
assert all(smooth(y)[:3] == [0, 0, 0] for k, y in SMOOTH if k < 232)
assert all(smooth(y)[2] == 0 for k, y in SMOOTH if k < 312)
assert [smooth(y) for _, y in USED] == [[3, 5, 0, 0], [0, 5, 0, 0], [2, 4, 1, 0]]
LOGS = (1344, 1278, 664, 1)
assert all(pow(R, L, P) == b for L, b in zip(LOGS, BASE))
for k, y in USED:
    assert sum(e * L for e, L in zip(smooth(y), LOGS)) % (P - 1) == k

ALT = ("A scatter plot with k from 1 to 2037 on the horizontal axis and 7 to the k modulo 2039 on the vertical axis. "
       "All 2037 values are faint grey dots spread over the square. The 188 values that factor over 2, 3, 5 and 7 are "
       "dark dots; they lie on curved streaks, and many of them lie low, near the axis, since small numbers are more often smooth. Three dark dots "
       "are circled and labelled with k = 232, 276 and 312.")


@figure("c9-dlgc-relations", size=(4.6, 2.6), aspect="auto", alt=ALT)
def relations(c):
    c.axes(0, 2100, 0, 2150, xlabel="k", ylabel=r"7^k \bmod 2039", xticks=(500, 1000, 1500, 2000),
           yticks=(500, 1000, 1500, 2000))
    c.scatter([(k, y) for k, y in VALS], color="light", r=0.7)
    c.scatter([(k, y) for k, y in SMOOTH], color="accent", r=1.3)
    for (k, y), pos in zip(USED, ("above left", "above", "above right")):
        c.point((k, y), hollow=True, r=3.2, color="ink")
        c.label((k, y), str(k), pos=pos, size="scriptsize", gap=4)
    c.scatter(USED, color="accent", r=1.3)
