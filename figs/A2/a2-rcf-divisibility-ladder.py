"""A2, Chapter 7, fig:rcf-divisibility-ladder. The invariant factors d_1 = x - 1, d_2 = (x - 1)(x^2 + 1) and
d_3 = (x - 1)^2 (x^2 + 1) of an 8 x 8 matrix over Q.

Three rungs from bottom to top, joined by arrows that name the factor of each step. The top is m_A, and the product of
the three is chi_A, of degree 8. The method: the program multiplies the polynomials as integer lists and checks the
degrees and the product.
"""

from mhb.figlib import WIDE, figure


def mul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


XM1, X2P1 = [-1, 1], [1, 0, 1]
d1 = XM1
d2 = mul(d1, X2P1)
d3 = mul(d2, XM1)
chi = mul(mul(d1, d2), d3)
assert len(d1) - 1 + len(d2) - 1 + len(d3) - 1 == 8 == len(chi) - 1
assert d3 == mul(mul(XM1, XM1), X2P1)
RUNGS = ["d_1 = x - 1", "d_2 = (x - 1)(x^2 + 1)", "m_A = d_3 = (x - 1)^2(x^2 + 1)"]
STEPS = [r"\times (x^2 + 1)", r"\times (x - 1)"]

ALT = ("A ladder of three rungs. Bottom: d1 = x minus 1, degree 1. Middle: d2 = x minus 1 times x squared plus 1, "
       "degree 3. Top: m A = d3 = x minus 1 squared times x squared plus 1, degree 4. Arrows up are labelled "
       "times x squared plus 1 and times x minus 1. At the side: chi A = d1 d2 d3, of degree 1 + 3 + 4 = 8.")

DY = 0.75
W = 2.4


@figure("a2-rcf-divisibility-ladder", size=(WIDE, 2.1), alt=ALT)
def ladder(c):
    c.segment((0, -0.1), (0, 2 * DY + 0.1), color="muted", width=0.6)
    c.segment((W, -0.1), (W, 2 * DY + 0.1), color="muted", width=0.6)
    for i, r in enumerate(RUNGS):
        y = i * DY
        c.segment((0, y), (W, y), color="accent" if i == 2 else "ink", width=1.0)
        c.label((W / 2, y), r, pos="above", size="footnotesize", gap=2, color="accent" if i == 2 else "ink")
        c.label((W, y), f"\\deg = {[1, 3, 4][i]}", pos="right", size="scriptsize", color="muted", gap=6)
    for i, s in enumerate(STEPS):
        c.arrow((-0.25, i * DY + 0.1), (-0.25, (i + 1) * DY - 0.1), color="muted", label=s, pos="left", at=0.5)
    c.label((W + 1.0, DY), r"\chi_A = d_1 d_2 d_3, \ \deg = 8", pos="right", size="footnotesize")
