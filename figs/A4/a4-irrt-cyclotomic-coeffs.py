"""A4, Chapter 6, fig:irrt-cyclotomic-coeffs. The coefficients of cyclotomic polynomials.

Phi_n is computed by exact division: x^n - 1 is the product of Phi_d over the divisors d of n. Left: the largest
absolute value of a coefficient of Phi_n for n = 1 to 105. Right: the 49 coefficients of Phi_105. The program checks
that the height is 1 for n < 105 and 2 for n = 105, and that the coefficients -2 of Phi_105 sit at x^7 and x^41.
"""

from mhb.figlib import FULL, figure, tint


def divide(f, g):
    """Exact division of integer polynomials, g monic; lists from the constant term up."""
    f = f[:]
    q = [0] * (len(f) - len(g) + 1)
    for s in range(len(q) - 1, -1, -1):
        c = f[s + len(g) - 1]
        q[s] = c
        for i, b in enumerate(g):
            f[s + i] -= c * b
    assert not any(f)
    return q


PHI = {}
for n in range(1, 106):
    f = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d == 0:
            f = divide(f, PHI[d])
    PHI[n] = f
HEIGHT = [max(abs(c) for c in PHI[n]) for n in range(1, 106)]
assert all(h == 1 for h in HEIGHT[:104]) and HEIGHT[104] == 2
C105 = PHI[105]
assert len(C105) == 49 and [k for k, c in enumerate(C105) if c == -2] == [7, 41]
assert C105 == C105[::-1]

ALT = ("Two panels. Left: dots at height 1 for n = 1 to 104 and one dot at height 2 for n = 105. Right: 49 thin "
       "columns for the coefficients of Phi_105 at the exponents 0 to 48, with values -2, -1, 0 and 1; the two "
       "columns at -2 are at the exponents 7 and 41.")


@figure("a4-irrt-cyclotomic-coeffs", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def coeffs(a, b):
    a.axes(0, 108, 0, 2.3, xlabel="n", ylabel="", xticks=[0, 35, 70, 105], yticks=[1, 2], zero="", over=4)
    for n, h in enumerate(HEIGHT, start=1):
        a.point((n, h), color="accent" if h > 1 else "ink", r=2.2 if h > 1 else 0.9)
    a.label((105, 2), "105", pos="left", size="scriptsize")
    b.axes(-1, 49, -2.3, 1.6, xlabel="", ylabel="", xticks=(), yticks=[-2, -1, 1], zero="", over=1.5)
    for k in (7, 41):
        b.label((k, -2), str(k), pos="below", size="scriptsize")
    b.label((0, 0), "0", pos="below left", size="scriptsize")
    b.label((48, 0), "48", pos="below right", size="scriptsize")
    for k, cf in enumerate(C105):
        if cf:
            b.path([(k - 0.35, 0), (k + 0.35, 0), (k + 0.35, cf), (k - 0.35, cf)], closed=True,
                   color="accent" if cf == -2 else "ink", width=0.3,
                   fill=tint("accent", 0.4) if cf == -2 else tint("muted", 0.55))
