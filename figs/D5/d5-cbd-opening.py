"""D5, Chapter 4, fig:cbd-opening. The largest binary codes, A_2(n, d) for n <= 9 and d = 3, 4, 5.

The upper bound A_2(8, 3) = A_2(9, 4) <= 20 is from best1978. The program proves again all of them except A_2(8, 3) and
A_2(9, 3): a greedy code (or, for A_2(9, 5) = 6, a listed code) gives each value as a lower bound, and the bounds of
Chapter 4 give the same number as an upper bound: the Hamming bound, the Plotkin bound for even d in the form
2 floor(d/(2d - n)) of exr:cbd-plotkin-even, and the rule A_2(n, d) = A_2(n + 1, d + 1) for odd d. For n = 8 and 9 with d = 3 it checks only listed codes with 20 and 40 words.
The package examples/D5/bounds also finds the values by a clique search, except those two and A_2(9, 4).
"""

from math import comb, log2

from mhb.figlib import FULL, figure, tint

TABLE = {3: [2, 2, 4, 8, 16, 20, 40], 4: [2, 2, 4, 8, 16, 20], 5: [2, 2, 2, 4, 6]}
A = {(n, d): v for d, row in TABLE.items() for n, v in zip(range(d, 10), row)}
CODE8 = [5, 11, 34, 55, 60, 78, 82, 109, 123, 134, 154, 157, 168, 175, 177, 201, 215, 227, 228, 254]
CODE9 = [5, 8, 30, 47, 48, 66, 93, 100, 105, 115, 148, 155, 161, 170, 189, 199, 204, 209, 246, 248, 267, 279, 290,
         300, 313, 321, 334, 340, 359, 378, 390, 397, 408, 435, 446, 466, 479, 480, 491, 501]
CODE95 = [16, 45, 223, 371, 394, 484]


def dist(code):
    return min((x ^ y).bit_count() for i, x in enumerate(code) for y in code[:i])


def lexicode(n, d):
    code = []
    for x in range(2**n):
        if all((x ^ c).bit_count() >= d for c in code):
            code.append(x)
    return code


def upper(n, d):
    m, e = (n, d) if d % 2 == 0 else (n + 1, d + 1)  # the even form
    p, f = m - 1, e - 1  # the odd form
    best = 2**p // sum(comb(p, i) for i in range((f - 1) // 2 + 1))
    if 2 * e > m:
        best = min(best, 2 * (e // (2 * e - m)))
    if 2 * e == m:
        best = min(best, 4 * e)
    return best


assert dist(CODE8) >= 3 and len(CODE8) == A[8, 3] and dist(CODE9) >= 3 and len(CODE9) == A[9, 3]
assert dist(CODE95) >= 5 and len(CODE95) == A[9, 5]
assert A[9, 4] == A[8, 3] and A[9, 3] == 2 * A[8, 3]
for (n, d), v in A.items():
    if (n, d) not in {(8, 3), (9, 3), (9, 4)}:
        assert upper(n, d) == v, (n, d, v, upper(n, d))
        assert (n, d) == (9, 5) or len(lexicode(n, d)) == v

ALT = ("A table of cells with columns for the length n from 3 to 9 and rows for d = 3, 4 and 5. Larger numbers have a "
       "darker tint. Row d = 3 reads 2, 2, 4, 8, 16, 20, 40. Row d = 4 starts at n = 4 and reads 2, 2, 4, 8, 16, 20. "
       "Row d = 5 starts at n = 5 and reads 2, 2, 2, 4, 6. The cells with 20 and 40 are framed.")


@figure("d5-cbd-opening", size=(FULL, 1.75), alt=ALT)
def opening(c):
    w = 1.7
    for (n, d), v in A.items():
        x, y = (n - 3) * w, 3 - d
        c.polygon([(x, y), (x + w, y), (x + w, y + 1), (x, y + 1)], color="muted", width=0.4,
                  fill=tint("accent", 0.97 - 0.62 * log2(v) / log2(40)))
        c.label((x + w / 2, y + 0.5), str(v), pos="center", size="small", gap=0)
    for n, d in ((8, 3), (9, 3), (9, 4)):
        x, y = (n - 3) * w, 3 - d
        c.polygon([(x + 0.06, y + 0.06), (x + w - 0.06, y + 0.06), (x + w - 0.06, y + 0.94), (x + 0.06, y + 0.94)],
                  color="ink", width=1.1)
    for n in range(3, 10):
        c.label(((n - 3) * w + w / 2, 1.08), str(n), pos="above", size="footnotesize", color="muted")
    c.label((-0.2, 1.08), "n =", pos="above left", size="footnotesize", color="muted")
    for d in (3, 4, 5):
        c.label((-0.15, 3.5 - d), f"d = {d}", pos="left", size="footnotesize", color="muted")
