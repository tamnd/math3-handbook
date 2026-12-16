"""D12, Chapter 10, fig:str-opening. Letter comparisons of the naive matcher and of KMP on a hard text.

The text is t = a^63 b, of length n = 64, and the pattern is p = a^(m-1) b for m = 1, ..., 32. The program counts the
letter comparisons of alg:str-naive and of alg:str-kmp with the same rules as the Go package: one comparison per
test of a pattern letter against a text letter. It checks that the naive count is m (n - m + 1) and that the KMP
count never exceeds 2n, as thm:str-kmp states. The plot shows both counts against m.
"""

from mhb.figlib import FULL, figure

N = 64
T = "a" * (N - 1) + "b"


def naive(t, p):
    cmp = 0
    for s in range(len(t) - len(p) + 1):
        for j in range(len(p)):
            cmp += 1
            if t[s + j] != p[j]:
                break
    return cmp


def prefix(p):
    pi, k = [0] * (len(p) + 1), 0
    for q in range(2, len(p) + 1):
        while k > 0 and p[k] != p[q - 1]:
            k = pi[k]
        if p[k] == p[q - 1]:
            k += 1
        pi[q] = k
    return pi


def kmp(t, p):
    pi, q, cmp = prefix(p), 0, 0
    for ch in t:
        while True:
            cmp += 1
            if p[q] == ch:
                q += 1
                break
            if q == 0:
                break
            q = pi[q]
        if q == len(p):
            q = pi[q]
    return cmp


MS = list(range(1, 33))
NAIVE = [naive(T, "a" * (m - 1) + "b") for m in MS]
KMP = [kmp(T, "a" * (m - 1) + "b") for m in MS]
for m, a, b in zip(MS, NAIVE, KMP):
    assert a == m * (N - m + 1) and b <= 2 * N
assert max(NAIVE) == 32 * 33

S = 1 / 100   # one unit of height is 100 comparisons
ALT = ("A plot against the pattern length m from 1 to 32, for the text of 63 letters a and one b. The naive count is "
       "a rising parabola m times (65 minus m), from " + str(NAIVE[0]) + " at m = 1 to " + str(NAIVE[-1]) +
       " at m = 32. The KMP count stays flat, between " + str(min(KMP)) + " and " + str(max(KMP)) +
       ", under a dashed line at 2n = 128.")


@figure("d12-str-opening", size=(FULL, 2.6), alt=ALT, aspect="auto")
def opening(c):
    c.axes(0, 33, 0, 11, xlabel="m", ylabel="", xticks=[1, 8, 16, 24, 32], yticks=[2, 4, 6, 8, 10],
           yticklabels=["200", "400", "600", "800", "1000"], over=0.4)
    c.path([(m, v * S) for m, v in zip(MS, NAIVE)], color="series1", width=1.0)
    c.path([(m, v * S) for m, v in zip(MS, KMP)], color="series2", width=1.0)
    c.segment((0, 2 * N * S), (33, 2 * N * S), color="muted", width=0.6, dash="dashed")
    c.text((3, 9.6), "naive: m(n - m + 1)", pos="right", color="series1")
    c.text((20, 0.55), "KMP", pos="right", color="series2")
    c.text((33, 2 * N * S), "2n = 128", pos="right", color="muted")
