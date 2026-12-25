"""N11, Chapter 3, fig:ewk-fredholm. The norm of the solution of -u'' - mu u = f on (0, 1) with u(0) = u(1) = 0.

The norm in L^2 comes from the sine coefficients c_k of f: the square is the sum of (c_k/(pi^2 k^2 - mu))^2. The
variable is s = mu/pi^2. The program checks the value for s = 0, f = 1, where u = x(1 - x)/2 has the norm
120^(-1/2).
"""

import math

from mhb.figlib import FULL, figure

K = 400
CX = [math.sqrt(2) * (-1) ** (k + 1) / (k * math.pi) for k in range(1, K + 1)]
C1 = [math.sqrt(2) * (1 - (-1) ** k) / (k * math.pi) for k in range(1, K + 1)]


def norm(c, s):
    return math.sqrt(sum((a / (math.pi ** 2 * (k * k - s))) ** 2 for k, a in enumerate(c, 1) if a))


assert abs(norm(C1, 0) - 120 ** -0.5) < 1e-9
assert abs(norm(CX, 0) - math.sqrt(2 / 945)) < 1e-9
assert norm(C1, 4) < 0.05 and norm(CX, 4 + 1e-6) > 1e3

S0, S1, LOW, TOP = -3.0, 10.6, -3.0, 1.0


def pieces(c, poles):
    ends = [S0] + poles + [S1]
    for a, b in zip(ends, ends[1:]):
        pts = []
        for i in range(1601):
            s = a + (b - a) * i / 1600
            if s in poles:
                continue
            y = math.log10(norm(c, s))
            if y <= TOP:
                pts.append((s, y))
        yield pts


ALT = ("Two panels with the norm on a logarithmic scale from 0.001 to 10 against mu over pi squared from -3 to 10.6."
       " (a) The curve goes up without bound at 1, 4 and 9, and has a valley between two poles. (b) The curve goes "
       "up without bound at 1 and 9, and passes 4 without a pole. Dotted vertical lines mark 1, 4 and 9.")


@figure("n11-ewk-fredholm", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    for c, coef, poles, name in ((one, CX, [1.0, 4.0, 9.0], "f = x"), (two, C1, [1.0, 9.0], "f = 1")):
        c.axes(S0, S1, LOW, TOP, xlabel=r"\tfrac{\mu}{\pi^2}", ylabel=r"\lVert u \rVert", origin=(S0, LOW),
               xticks=[0, 1, 4, 9], yticks=[-3, -2, -1, 0, 1],
               yticklabels=["10^{-3}", "10^{-2}", "10^{-1}", "1", "10"], over=0.35)
        for s in (1, 4, 9):
            c.segment((s, LOW), (s, TOP), color="muted", width=0.5, dash="dotted")
        for pts in pieces(coef, poles):
            c.path(pts, color="accent", width=1.3)
        c.label((6.5, 0.6), name, pos="center", size="footnotesize")
