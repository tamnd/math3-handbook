"""A14, Chapter 9, fig:jns-crt. The Chinese remainder condition for n = 3: a triangle a1, a2, a3 whose sides carry
the joins phi_i v phi_j, and a centre a joined to each a_i by phi_i. Checked: in Z with phi_i the congruence mod
m_i for m = (4, 6, 9) and a = (1, 3, 6), each two a_i agree modulo gcd(m_i, m_j), and 33 solves the system."""

from math import gcd

from mhb.figlib import figure

M, A = (4, 6, 9), (1, 3, 6)
assert all((A[i] - A[j]) % gcd(M[i], M[j]) == 0 for i in range(3) for j in range(3))
assert all((33 - A[i]) % M[i] == 0 for i in range(3))

ALT = ("A triangle with the corners a1 at the lower left, a2 at the lower right and a3 at the top. Each side is "
       "marked with the join of the two congruences of its ends, such as phi1 v phi2 on the bottom side. A point a "
       "in the middle has dashed lines to the three corners, marked phi1, phi2 and phi3.")


@figure("a14-jns-crt", size=(3.2, 2.0), alt=ALT)
def crt(c):
    P = [(-1.5, 0), (1.5, 0), (0, 2.2)]
    mid = (0, 0.8)
    for i, j in ((0, 1), (1, 2), (0, 2)):
        c.segment(P[i], P[j], width=0.7)
        q = ((P[i][0] + P[j][0]) / 2, (P[i][1] + P[j][1]) / 2)
        side = "below" if (i, j) == (0, 1) else "right" if (i, j) == (1, 2) else "left"
        c.label(q, rf"\varphi_{i + 1} \vee \varphi_{j + 1}", pos=side, size="scriptsize")
    for i, p in enumerate(P):
        c.segment(mid, p, dash="dashed", color="series1", width=0.7)
        q = (0.55 * mid[0] + 0.45 * p[0], 0.55 * mid[1] + 0.45 * p[1])
        c.label(q, rf"\varphi_{i + 1}", pos="above" if i < 2 else "right", color="series1", size="scriptsize")
    for i, p in enumerate(P):
        c.point(p, label=f"a_{i + 1}", pos=("left", "right", "above")[i], r=1.8)
    c.point(mid, label="a", pos="below", r=1.8, color="series1")
