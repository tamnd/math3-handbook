"""A4, Chapter 11, fig:noeth-primary-z. The primary ideals (p^k) of Z for p = 2, 3, 5, 7, and 360 = 8 . 9 . 5.

Column p lists (p), (p^2), (p^3), (p^4) from the top, joined by lines for the inclusions. The program checks the
factorization 360 = 2^3 3^2 5 by trial division, so the marked ideals are (8), (9) and (5), and their intersection,
the ideal of the least common multiple, is (360).
"""

from math import lcm

from mhb.figlib import WIDE, figure

PRIMES = [2, 3, 5, 7]
K = 4


def factor(n):
    out, p = {}, 2
    while n > 1:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    return out


F = factor(360)
assert F == {2: 3, 3: 2, 5: 1}
MARK = {(p, e) for p, e in F.items()}
assert lcm(*(p ** e for p, e in F.items())) == 360
DX, DY = 1.3, 0.62

ALT = ("Four columns, for the primes 2, 3, 5 and 7. Each column lists the ideals (p), (p^2), (p^3), (p^4) from top "
       "to bottom, joined by vertical lines, and ends with dots. The ideals (8), (9) and (5) are circled. Below the "
       "columns is the equation (8) intersect (9) intersect (5) = (360).")


@figure("a4-noeth-primary-z", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def primary(c):
    for i, p in enumerate(PRIMES):
        x = i * DX
        for k in range(1, K + 1):
            y = -k * DY
            text = f"({p})" if k == 1 else f"({p}^{k})"
            c.label((x, y), text, pos="center", size="small")
            if (p, k) in MARK:
                c.rounded_rect(x - 0.3, y - 0.19, x + 0.3, y + 0.19, 0.12, color="accent", width=1.0)
            if k < K:
                c.segment((x, y - 0.2), (x, y - DY + 0.2), color="muted", width=0.6)
        c.label((x, -(K + 0.75) * DY), r"\vdots", pos="center", size="small", color="muted")
    c.label((1.5 * DX, -(K + 1.75) * DY), r"(8) \cap (9) \cap (5) = (360)", pos="center", size="small")
