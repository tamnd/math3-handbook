"""A10, Chapter 10, fig:grss-s3. The second page for C_3 in S_3 with integer coefficients."""

from math import gcd

from mhb.figlib import FULL, figure

M = 6


def order(p, q):
    """The order of H^p(C_2, H^q(C_3, Z)), and 0 for the infinite cyclic group."""
    if q == 0:
        return 0 if p == 0 else 2 if p % 2 == 0 else 1
    if q % 2:
        return 1
    v = (-1) ** (q // 2) % 3
    norm = (1 + v) % 3
    fixed, killed = gcd(v - 1, 3), gcd(norm, 3)
    return fixed if p == 0 else fixed * killed // 3


def total(n):
    r = 1
    for p in range(n + 1):
        r *= order(p, n - p)
    return r


assert [total(n) for n in range(9)] == [0, 1, 2, 1, 6, 1, 2, 1, 6]

ALT = ("A grid of places with p and q from 0 to 6. The place (0, 0) has the group Z. On the row q equal to 0 the places "
       "with p equal to 2, 4 and 6 have the group Z mod 2. On the column p equal to 0 the place with q equal to 4 has the "
       "group Z mod 3. All other places have a small dot. A gray line joins the places with p plus q equal to 4, from "
       "Z mod 3 at the top left to Z mod 2 at the bottom right.")
S = 1.35


@figure("a10-grss-s3", size=(FULL, 2.7), alt=ALT)
def s3(c):
    for i in range(4):
        a, b = (S * i, 0.8 * (4 - i)), (S * (i + 1), 0.8 * (3 - i))
        c.segment((a[0] + 0.12 * S, a[1] - 0.12 * 0.8), (b[0] - 0.12 * S, b[1] + 0.12 * 0.8), color="light", width=1.6)
    for p in range(M + 1):
        for q in range(M + 1):
            n = order(p, q)
            if n == 1:
                c.point((S * p, 0.8 * q), r=1.3, color="muted")
            else:
                c.label((S * p, 0.8 * q), r"\mathbb{Z}" if n == 0 else rf"\mathbb{{Z}}/{n}", pos="center",
                        color="accent" if p + q == 4 else "ink", size="small", halo=True)
        c.label((S * p, -0.6), str(p), pos="center", size="footnotesize")
        c.label((-0.8, 0.8 * p), str(p), pos="center", size="footnotesize")
    c.label((S * M + 0.7, -0.6), "p", pos="center")
    c.label((-0.8, 0.8 * M + 0.5), "q", pos="center")
