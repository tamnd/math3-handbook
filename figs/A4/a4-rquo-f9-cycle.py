"""A4, Chapter 2, fig:rquo-f9-cycle. The eight nonzero elements of F_9 as the powers of beta = alpha + 1.

Here F_9 = F_3[x]/(x^2 + 1) and alpha is the class of x, so alpha^2 = -1 = 2. The program computes beta^k for
k = 0, ..., 7, checks that they are the eight nonzero elements, each once, and that beta^8 = 1. The even powers, the
squares, are 1, 2alpha, 2 and alpha; they are marked apart.
"""

import math

from mhb.figlib import FULL, figure


def mul(u, v):
    a, b = u
    c, d = v
    return ((a * c - b * d) % 3, (a * d + b * c) % 3)


BETA = (1, 1)
POW = [(1, 0)]
for _ in range(8):
    POW.append(mul(POW[-1], BETA))
assert POW[8] == (1, 0)
assert sorted(POW[:8]) == sorted((a, b) for a in range(3) for b in range(3) if (a, b) != (0, 0))
assert [POW[k] for k in (0, 2, 4, 6)] == [(1, 0), (0, 2), (2, 0), (0, 1)]


def name(u):
    a, b = u
    parts = []
    if a:
        parts.append(str(a))
    if b:
        parts.append(r"\alpha" if b == 1 else rf"{b}\alpha")
    return "+".join(parts)


ALT = ("Eight points on a circle, the powers beta to the 0 up to beta to the 7, going counterclockwise from the right. "
       "Each is labelled with its power and its value: 1, alpha plus 1, 2 alpha, 2 alpha plus 1, 2, 2 alpha plus 2, "
       "alpha, alpha plus 2. Arrows between neighbours show multiplication by beta. The even powers 1, 2 alpha, 2 and "
       "alpha are drawn larger. The point 0 sits in the middle.")


@figure("a4-rquo-f9-cycle", size=(FULL, 2.5), alt=ALT)
def f9(c):
    r = 1.4
    pts = [(r * math.cos(math.pi * k / 4), r * math.sin(math.pi * k / 4)) for k in range(8)]
    for k in range(8):
        a0, a1 = 45 * k + 7, 45 * (k + 1) - 7
        c.arc((0, 0), r, a0, a1, color="muted", width=0.6, arrow="->")
    for k, p in enumerate(pts):
        even = k % 2 == 0
        c.point(p, color="accent" if even else "ink", r=3.0 if even else 2.2)
        lab = rf"\beta^{k} = {name(POW[k])}"
        c.label(p, lab, pos=45 * k, size="footnotesize", gap=5)
    c.point((0, 0), "0", pos="below", r=2.2, color="muted")
