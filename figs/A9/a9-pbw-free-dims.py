"""A9, Chapter 10, fig:pbw-free-dims. The dimensions of the free Lie algebra on two letters in degree 1 to 6.

The program computes them from sum of d l_d = 2^m and again as numbers of primitive words up to rotation.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

DIM = {}
for m in range(1, 7):
    DIM[m] = (2 ** m - sum(d * DIM[d] for d in range(1, m) if m % d == 0)) // m
    words = {"".join(w) for w in product("xy", repeat=m)}
    classes = {min(w[i:] + w[:i] for i in range(m)) for w in words
               if len({w[i:] + w[:i] for i in range(m)}) == m}
    assert len(classes) == DIM[m]
assert list(DIM.values()) == [2, 1, 2, 3, 6, 9]

assert all(sum(d * DIM[d] for d in DIM if m % d == 0) == 2 ** m for m in DIM)

ALT = ("Six bars of height 2, 1, 2, 3, 6, 9 for m = 1 to 6. Under the bars stand the sums 2, 4, 8, 16, 32 and 64 of "
       "d times l_d over the divisors d of m.")


@figure("a9-pbw-free-dims", size=(FULL, 2.7), alt=ALT)
def free_dims(c):
    s, k, w = 0.8, 0.17, 0.42
    for m, n in DIM.items():
        x = m * s
        c.polygon([(x - w / 2, 0), (x + w / 2, 0), (x + w / 2, k * n), (x - w / 2, k * n)], fill=tint("accent", 0.7),
                  color="accent", width=0.5)
        c.label((x, k * n), str(n), pos="above", size="footnotesize")
        c.label((x, -0.03), str(m), pos="below", size="footnotesize")
        c.label((x, -0.36), str(2 ** m), pos="below", size="footnotesize", color="accent")
    c.segment((0.45, 0), (6.4 * s, 0), color="ink", width=0.6)
    c.label((0.4, -0.03), "m", pos="below left", size="footnotesize")
    c.label((0.4, 0.75), r"\ell_m", pos="left", size="footnotesize")
    c.label((0.4, -0.36), r"\sum d\,\ell_d", pos="below left", size="footnotesize", color="accent")
