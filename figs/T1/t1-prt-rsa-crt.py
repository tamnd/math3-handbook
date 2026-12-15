"""T1, Chapter 11, fig:prt-rsa-crt. RSA decryption with one power modulo N against two powers and the CRT.

Top: c goes to m = c^d mod N, one power with an exponent of 2k bits modulo a number of 2k bits. Bottom: c goes to
m_1 = c^(d_p) mod p and m_2 = c^(d_q) mod q, two powers with exponents and moduli of k bits, and the Chinese
remainder theorem joins m_1 and m_2 into m. A power costs about (bits of the exponent) × (bits of the modulus)^2, so
each half-size power costs 1/8 of the full one, and the two together 1/4. The program checks the costs.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint

FULL_COST = 2 ** 3
HALF_COST = 1
assert Fraction(2 * HALF_COST, FULL_COST) == Fraction(1, 4)

ALT = ("Two paths from a box c to a box m. The upper path has one box, c to the d mod N, labelled cost 1. The lower "
       "path splits into two boxes, c to the d_p mod p and c to the d_q mod q, each labelled cost 1/8, which join "
       "in a box CRT before m.")


@figure("t1-prt-rsa-crt", size=(FULL, 1.9), aspect="auto", alt=ALT)
def plot(c):
    def box(x0, x1, y, text, color="muted", fill=None):
        c.rounded_rect(x0, y - 0.2, x1, y + 0.2, 0.05, color=color, width=0.6, fill=fill)
        c.label(((x0 + x1) / 2, y), text, pos="center", size="footnotesize")
    box(0, 0.6, 0, "c")
    box(6.0, 6.6, 0, "m")
    box(2.0, 4.4, 0.75, r"c^{d} \bmod N", "series2", tint("series2", 0.88))
    c.label((3.2, 0.95), r"\text{cost } 1", pos="above", size="scriptsize", color="series2")
    box(1.6, 3.4, -0.45, r"c^{d_p} \bmod p", "series1", tint("series1", 0.88))
    box(1.6, 3.4, -0.95, r"c^{d_q} \bmod q", "series1", tint("series1", 0.88))
    c.label((2.5, -1.15), r"\text{cost } \tfrac18 + \tfrac18", pos="below", size="scriptsize", color="series1")
    box(4.2, 5.2, -0.7, r"\text{CRT}", "series1")
    c.arrow((0.6, 0.1), (2.0, 0.75), color="muted", width=0.5)
    c.arrow((4.4, 0.75), (6.0, 0.1), color="muted", width=0.5)
    c.arrow((0.6, -0.1), (1.6, -0.45), color="muted", width=0.5)
    c.arrow((0.6, -0.15), (1.6, -0.95), color="muted", width=0.5)
    c.arrow((3.4, -0.45), (4.2, -0.65), color="muted", width=0.5)
    c.arrow((3.4, -0.95), (4.2, -0.75), color="muted", width=0.5)
    c.arrow((5.2, -0.7), (6.0, -0.1), color="muted", width=0.5)
