"""A6, Chapter 10, fig:ssm-opening. The ring Q[C_6] = Q[x]/(x^6 - 1) as a bar of 6 dimensions.

The bar is cut by the four factors Phi_1, Phi_2, Phi_3, Phi_6 of x^6 - 1 into blocks of widths 1, 1, 2, 2, the
degrees of the factors. The program checks that the widths are the values of Euler's phi at the divisors of 6 and
that they add to 6.
"""

from math import gcd

from mhb.figlib import FULL, figure

N = 6
DIVS = [d for d in range(1, N + 1) if N % d == 0]
PHI = {d: sum(1 for a in range(1, d + 1) if gcd(a, d) == 1) for d in DIVS}
assert [PHI[d] for d in DIVS] == [1, 1, 2, 2] and sum(PHI.values()) == N
FIELD = {1: r"\mathbb{Q}", 2: r"\mathbb{Q}", 3: r"\mathbb{Q}(\omega)", 6: r"\mathbb{Q}(\omega)"}

ALT = ("A horizontal bar of six unit cells stands for the ring Q of C 6. It is cut into four blocks of widths 1, 1, "
       "2 and 2, labelled below by the factors Phi 1, Phi 2, Phi 3 and Phi 6 of x to the 6 minus 1, and above by "
       "the fields Q, Q, Q of omega and Q of omega.")

W, H, GAP = 1.0, 0.7, 0.18


@figure("a6-ssm-opening", size=(FULL, 1.4), alt=ALT)
def opening(c):
    x = 0.0
    for i, d in enumerate(DIVS):
        w = PHI[d] * W
        color = "accent" if i % 2 == 0 else "ink"
        c.region([(x, 0), (x + w, 0), (x + w, H), (x, H)], color=color, edge=color)
        for j in range(1, PHI[d]):
            c.path([(x + j * W, 0), (x + j * W, H)], color="muted", width=0.4, dash="dashed")
        c.label((x + w / 2, 0), rf"\Phi_{d}", pos="below", size="footnotesize")
        c.label((x + w / 2, H), FIELD[d], pos="above", size="footnotesize", color=color)
        x += w + GAP
    c.label((-0.1, H / 2), r"\mathbb{Q}[C_6] \cong", pos="left", size="footnotesize")
