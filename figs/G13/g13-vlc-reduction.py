"""G13, Chapter 6, fig:vlc-reduction. The point (2/3 : 4/5) of P^1 over Q in the fibres over the primes to 13."""

from fractions import Fraction

from mhb.figlib import FULL, figure

PRIMES = [2, 3, 5, 7, 11, 13]
A, B = Fraction(2, 3), Fraction(4, 5)


def order(x, p):
    n, a, b = 0, x.numerator, x.denominator
    while a % p == 0:
        n, a = n + 1, a // p
    while b % p == 0:
        n, b = n - 1, b // p
    return n


def reduce(p):
    """The coordinate u = b/a of the reduction in F_p, or None for infinity."""
    m = min(order(A, p), order(B, p))
    a, b = (x / Fraction(p) ** m for x in (A, B))
    a, b = (x.numerator * pow(x.denominator, -1, p) % p for x in (a, b))
    assert (a * 6 - b * 5) % p == 0 and (a, b) != (0, 0)
    return b * pow(a, -1, p) % p if a else None


U = [reduce(p) for p in PRIMES]
assert U == [0, 0, None, 4, 10, 9]
TOP, DX = 14.5, 5.2
height = lambda u: TOP if u is None else u

ALT = ("Six columns of small dots over the primes 2, 3, 5, 7, 11 and 13. Each column has the dots 0 to p - 1 and one dot at the top level "
       "for infinity. A thin line joins the marked dots: 0, 0, infinity, 4, 10 and 9.")


@figure("g13-vlc-reduction", size=(FULL, 2.9), alt=ALT)
def reduction(c):
    c.segment((-1.4, TOP), (5 * DX + 1.4, TOP), color="light", width=0.6)
    c.segment((-1.4, 0), (5 * DX + 1.4, 0), color="light", width=0.6)
    c.label((-1.4, TOP), "\\infty", pos="left", gap=6)
    c.label((-1.4, 0), "u = 0", pos="left", gap=6)
    c.polyline([(i * DX, height(u)) for i, u in enumerate(U)], color="accent", width=0.8, dash="dashed")
    for i, (p, u) in enumerate(zip(PRIMES, U)):
        for v in [*range(p), None]:
            if v != u:
                c.point((i * DX, height(v)), color="muted", r=1.4)
        c.point((i * DX, height(u)), color="accent", r=2.8)
        x, pos, gap = {0: (i * DX - 0.7, "above", 4), 4: (i * DX, "right", 7), 9: (i * DX, "right", 7)}.get(u, (i * DX, "above", 7))
        c.label((x, height(u)), "\\infty" if u is None else str(u), pos=pos, gap=gap, color="accent", size="footnotesize")
        c.label((i * DX, 0), f"p = {p}" if i == 0 else str(p), pos="below", gap=9)
