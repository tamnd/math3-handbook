"""F14, Chapter 2, fig:mlch-isbell. Isbell's example with numbers.

The number 2^m (2n + 1) - 1 stands for the pair (m, n). The maps are f(n) = n + 1 and g(n) = 2n. The program computes
the product of maps through this numbering, the value of f × g at 2, and the two products of f, g and 1 at 2.
"""

from mhb.figlib import FULL, figure

from _f14 import Diagram


def num(m, n):
    return 2 ** m * (2 * n + 1) - 1


def pair(k):
    m, k = 0, k + 1
    while k % 2 == 0:
        m, k = m + 1, k // 2
    return m, (k - 1) // 2


assert all(num(*pair(k)) == k for k in range(500))
f, g, one = (lambda n: n + 1), (lambda n: 2 * n), (lambda n: n)
times = lambda u, v: lambda k: num(u(pair(k)[0]), v(pair(k)[1]))
assert pair(2) == (0, 1) and times(f, g)(2) == 9 and pair(9) == (1, 2)
assert (f(0), times(g, one)(1)) == (1, 3) and times(f, times(g, one))(2) == 13 == num(1, 3)
assert (times(f, g)(0), one(1)) == (1, 1) and times(times(f, g), one)(2) == 5 == num(1, 1)

ALT = ("Left: a table with the columns m = 0 to 3 and the rows n = 0 to 3. Its rows are 0, 1, 3, 7, then 2, 5, 11, 23, "
       "then 4, 9, 19, 39, then 6, 13, 27, 55. An arrow with the name f times g goes from 2 to 9. Right: from 2 = (0, 1) "
       "the map f times (g times 1) leads up to (1, 3) = 13, and the map (f times g) times 1 leads down to (1, 1) = 5.")


@figure("f14-mlch-isbell", size=(FULL, 2.2), alt=ALT)
def isbell(a):
    d = Diagram(a, size="small", label_size="footnotesize")
    for n in range(4):
        a.label((-1.0, 2.4 - 0.8 * n), f"n = {n}", pos="center", size="footnotesize", color="muted")
        a.label((0.9 * n, 3.1), f"m = {n}", pos="center", size="footnotesize", color="muted")
        for m in range(4):
            k = num(m, n)
            d.obj(f"k{k}", (0.9 * m, 2.4 - 0.8 * n), str(k), color="accent" if k in (2, 9) else "ink")
    a.segment((-0.5, 3.4), (-0.5, -0.3), color="light", width=0.6)
    a.segment((-1.4, 2.8), (3.1, 2.8), color="light", width=0.6)
    d.arr("k2", "k9", "", color="accent")
    a.label((0.68, 1.2), r"f \times g", pos="right", color="accent", size="scriptsize")
    d.obj("s", (4.7, 1.2), "2 = (0, 1)")
    d.obj("u", (8.3, 2.2), "(1, 3) = 13", color="accent")
    d.obj("v", (8.3, 0.2), "(1, 1) = 5", color="accent")
    d.arr("s", "u", r"f \times (g \times 1)", offset=0.04)
    d.arr("s", "v", r"(f \times g) \times 1", side="right", offset=0.04)
