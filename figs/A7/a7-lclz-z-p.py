"""A7, Chapter 2, fig:lclz-z-p. Spec Z and Spec Z_(5), which keeps the primes inside (5).

Top: Spec Z as a line of closed points with the generic point (0) as a band. Bottom: Spec Z_(5), with one closed
point (5) and the generic point (0). The program checks that the primes of Z inside (5) are (0) and (5), and that
the other primes meet the set of the integers prime to 5.
"""

from mhb.figlib import WIDE, figure, tint


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


PRIMES = [p for p in range(2, 14) if is_prime(p)]
KEPT = [p for p in PRIMES if p % 5 == 0]   # (p) lies inside (5) exactly when 5 divides p
assert KEPT == [5]
assert all(p % 5 != 0 for p in PRIMES if p != 5)   # p itself lies in S = Z minus (5), so (p) meets S

ALT = ("Top: a horizontal line with dots for the primes 2, 3, 5, 7, 11 and 13 inside a light band labeled (0), "
       "Spec Z. Bottom: one dot labeled (5) inside a short light band labeled (0), Spec Z_(5). A dashed line joins "
       "the dot 5 of the bottom to the dot 5 of the top.")

COL = "accent"


@figure("a7-lclz-z-p", size=(WIDE, 1.5), alt=ALT)
def z_p(c):
    xs = {p: 0.5 + 0.75 * i for i, p in enumerate(PRIMES)}
    c.path([(0.0, 1.0), (5.0, 1.0)], color=tint(COL, 0.8), width=9, layer=1)
    for p, x in xs.items():
        c.point((x, 1.0), color=COL)
        c.label((x, 1.12), f"({p})", pos="above", size="footnotesize")
    c.label((5.0, 1.0), r"(0) \quad \operatorname{Spec}\mathbb{Z}", pos="right", size="footnotesize")
    x5 = xs[5]
    c.path([(x5 - 0.6, 0.0), (x5 + 0.6, 0.0)], color=tint(COL, 0.8), width=9, layer=1)
    c.point((x5, 0.0), "(5)", pos="below", color=COL)
    c.segment((x5, 0.12), (x5, 0.88), color="muted", width=0.5, dash="dashed")
    c.label((x5 + 0.6, 0.0), r"(0) \quad \operatorname{Spec}\mathbb{Z}_{(5)}", pos="right", size="footnotesize")
