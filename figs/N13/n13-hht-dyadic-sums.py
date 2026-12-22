"""N13, Chapter 3, fig:hht-dyadic-sums. The blocks of the indices 1 to 16, and 13 = 8 + 4 + 1.

Row i has the blocks {l 2^i + 1, ..., (l + 1) 2^i}. The binary digits of 13 give one block in each of three rows. The
program checks that for every j from 1 to 16 the digits give a disjoint union {1, ..., j} with at most one block per
row.
"""

from mhb.figlib import figure


def blocks(j, m=4):
    out, start = [], 0
    for i in range(m, -1, -1):
        if j >> i & 1:
            assert start % 2 ** i == 0
            out.append((i, start // 2 ** i))
            start += 2 ** i
    assert start == j
    return out


for j in range(1, 17):
    b = blocks(j)
    assert len({i for i, _ in b}) == len(b)
    assert sorted(k for i, l in b for k in range(l * 2 ** i + 1, (l + 1) * 2 ** i + 1)) == list(range(1, j + 1))
DARK = blocks(13)
assert DARK == [(3, 0), (2, 2), (0, 12)]

ALT = ("Five rows of blocks over the indices 1 to 16. The lowest row has 16 blocks of length 1, then 8 of length 2, 4 of "
       "length 4, 2 of length 8 and one of length 16 at the top. Dark are the first block of length 8, the third of "
       "length 4 and the 13th of length 1.")


@figure("n13-hht-dyadic-sums", size=(4.6, 1.9), aspect="auto", alt=ALT)
def dyadic_sums(c):
    c.view(-1.6, 16.6, -0.9, 5.05)
    for i in range(5):
        n = 2 ** i
        for l in range(16 // n):
            dark = (i, l) in DARK
            p = [(l * n + 0.08, i + 0.14), ((l + 1) * n - 0.08, i + 0.14), ((l + 1) * n - 0.08, i + 0.86),
                 (l * n + 0.08, i + 0.86)]
            c.region(p, color="accent" if dark else "muted", k=0.35 if dark else 0.86, edge="accent" if dark else "muted",
                     width=0.6)
        c.label((-0.1, i + 0.5), str(n), pos="left", size="scriptsize")
    for k in range(1, 17):
        c.label((k - 0.5, 0.05), str(k), pos="below", size="scriptsize", color="ink" if k <= 13 else "muted")
