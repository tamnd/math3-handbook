"""F5, Chapter 6, fig:halt-busy-beaver. Sigma(n) and S(n) for n <= 5 beside 2^n and n!, on a scale of log_10.

The values of Sigma and S are those of the table of Chapter 2 (sec:turm-busy-beaver). The program checks the
comparisons of the text: Sigma(4) = 13 < 2^4, Sigma(5) = 4098 > 34 * 5!, and S(5) / 5! = 393 140.6, about
393 000.
"""

import math

from mhb.figlib import FULL, figure

SIGMA = [1, 4, 6, 13, 4098]
S = [1, 6, 21, 107, 47_176_870]
NS = [1, 2, 3, 4, 5]
POW = [2 ** n for n in NS]
FACT = [math.factorial(n) for n in NS]
assert SIGMA[3] < POW[3] and SIGMA[4] > 34 * FACT[4] and round(S[4] / FACT[4], -3) == 393_000

ALT = ("A plot of log base 10 against n from 1 to 5. The curve 2^n rises to 32 and the curve n! to 120. The curve "
       "Sigma(n) takes the values 1, 4, 6, 13, below both at n = 4, then jumps to 4098 at n = 5. The curve S(n) is 1, 6, "
       "21, 107 and then 47 176 870, near the top at 7.7.")


@figure("f5-halt-busy-beaver", size=(FULL * 0.85, 2.6), alt=ALT)
def busy_beaver(c):
    sx, sy = 0.85, 0.3
    c.axes(0, 5 * sx + 0.1, 0, 8 * sy, xlabel="n", ylabel=r"\log_{10}",
           xticks=[n * sx for n in NS], xticklabels=[str(n) for n in NS],
           yticks=[k * 2 * sy for k in range(5)], yticklabels=[str(2 * k) for k in range(5)], zero="")
    curves = [(POW, "muted", "2^n", 0.0), (FACT, "ink", "n!", 0.0), (SIGMA, "accent", r"\Sigma(n)", 0.0),
              (S, "accent", "S(n)", 0.0)]
    for vals, col, name, dy in curves:
        pts = [(n * sx, math.log10(v) * sy) for n, v in zip(NS, vals)]
        c.path(pts, color=col, width=0.9, dash="dashed" if name == "S(n)" else "solid")
        for p in pts:
            c.point(p, color=col, r=1.2)
        c.label(pts[-1], name, pos="right", size="footnotesize", color=col)
