"""A3, Chapter 5, fig:syl-pascal-mod-p. Pascal's triangle modulo 3, with the entries C(3^k m, 3^k) marked.

Rows 0 to 26 of Pascal's triangle, each entry shaded by its remainder modulo 3. The ringed entries are C(3^k m, 3^k)
with 3 not dividing m; the lemma of the chapter says that such an entry is congruent to m modulo 3, so it is never a
multiple of 3. The program checks the lemma for all these entries and for p = 2, 3, 5, 7 up to row 200.
"""

from math import comb

from mhb.figlib import FULL, figure, tint

N = 27


def split(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k, n


for p in (2, 3, 5, 7):
    for n in range(1, 201):
        k, m = split(n, p)
        assert comb(n, p ** k) % p == m % p
MARKED = []
for n in range(1, N):
    k, m = split(n, 3)
    MARKED.append((n, 3 ** k))
    assert comb(n, 3 ** k) % 3 == m % 3 != 0

ALT = ("A triangle of 27 rows of small dots: Pascal's triangle with each entry shaded by its remainder modulo 3, "
       "white for 0, light for 1 and dark for 2. The white entries form a pattern of triangles in triangles. In each "
       "row n from 1 on one entry is ringed, the entry C(n, 3^k) where 3^k is the largest power of 3 that divides n, "
       "and none of the ringed entries is white.")


@figure("a3-syl-pascal-mod-p", size=(FULL * 0.8, 2.9), alt=ALT)
def pascal(c):
    col = {0: "white", 1: tint("series1", 0.55), 2: "series1"}
    s = 0.18
    marked = set(MARKED)
    for n in range(N):
        for r in range(n + 1):
            x, y = (r - n / 2) * s, -n * s * 0.87
            v = comb(n, r) % 3
            c.circle((x, y), s * 0.36, fill=col[v], color="muted" if v == 0 else col[v], width=0.3)
            if (n, r) in marked:
                c.circle((x, y), s * 0.55, color="ink", width=0.9)
    c.text(((N - 1) / 2 * s + 0.1, -(N - 1) * s * 0.87), "row 26", pos="right", size="scriptsize")
