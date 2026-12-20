"""A6, Chapter 13, fig:csa-class-equation. The values Phi_n(q) against the line q - 1, for q = 2 and q = 3.

Each panel plots n = 2, ..., 6 to the right and log_10 Phi_n(q) up, with a dashed line at the height log_10(q - 1).
For q = 2 the values are 3, 7, 5, 31, 3; for q = 3 they are 4, 13, 10, 121, 7. Every value is more than q - 1, which
is the bound the proof of thm:csa-little-wedderburn uses. The program builds Phi_n over Z by dividing x^n - 1 by
Phi_d for the divisors d < n of n, evaluates at q, checks the two lists and checks Phi_n(q) > q - 1 for each value drawn.
"""

import math

from mhb.figlib import FULL, figure


def pdiv(num, den):
    """Exact division of integer polynomials (lists of coefficients, lowest degree first; den monic)."""
    num = num[:]
    out = [0] * (len(num) - len(den) + 1)
    for k in range(len(out) - 1, -1, -1):
        c = num[k + len(den) - 1]
        out[k] = c
        for t, d in enumerate(den):
            num[k + t] -= c * d
    assert not any(num), "the division is not exact"
    return out


CYC = {}
for n in range(1, 7):
    p = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d == 0:
            p = pdiv(p, CYC[d])
    CYC[n] = p


def phi(n, q):
    return sum(c * q ** k for k, c in enumerate(CYC[n]))


NS = range(2, 7)
VALUES = {q: [phi(n, q) for n in NS] for q in (2, 3)}
assert VALUES == {2: [3, 7, 5, 31, 3], 3: [4, 13, 10, 121, 7]}
for q, vals in VALUES.items():
    assert all(v > q - 1 for v in vals)

ALT = ("Two plots side by side, for q = 2 and q = 3, with n from 2 to 6 across and a scale of logarithms up. A dot "
       "for each value of Phi n of q, labelled with the value: 3, 7, 5, 31, 3 on the left and 4, 13, 10, 121, 7 on "
       "the right. A dashed horizontal line marks q minus 1, which is 1 on the left and 2 on the right. Every dot "
       "lies above the line.")

YS = 1.2          # the height of one factor 10


@figure("a6-csa-class-equation", size=(FULL, 2.2), panels=2, alt=ALT)
def class_equation(left, right):
    for c, q in ((left, 2), (right, 3)):
        top = YS * math.log10(150)
        yb = YS * math.log10(0.5)
        c.segment((1.5, yb), (6.5, yb), color="muted", width=0.5)
        c.segment((1.5, yb), (1.5, top), color="muted", width=0.5)
        for v in (1, 10, 100):
            y = YS * math.log10(v)
            c.tick((1.5, y), direction=(1, 0))
            c.label((1.5, y), str(v), pos="left", size="scriptsize", color="muted")
        for n in NS:
            c.label((n, yb), str(n), pos="below", size="scriptsize", color="muted")
        yq = YS * math.log10(q - 1)
        c.segment((1.5, yq), (6.5, yq), color="ink", width=0.6, dash="dashed")
        c.label((6.5, yq), rf"q - 1 = {q - 1}", pos="above left", size="scriptsize")
        for n, v in zip(NS, VALUES[q]):
            c.point((n, YS * math.log10(v)), str(v), pos="above", color="accent", size="scriptsize")
        c.label((4, top + 0.25), rf"\Phi_n({q})", pos="center", size="footnotesize")
