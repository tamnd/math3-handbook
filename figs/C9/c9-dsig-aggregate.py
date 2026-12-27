"""C9, Chapter 8, fig:dsig-aggregate. Two BLS signatures become one, and one check tests both.

The numbers are those of the example in Section 8.7: the curve y^2 = x^3 + x over F_1019, the point P0 = (568, 136)
of order 17, the signatures (493, 621) on "buy" and (406, 115) on "sell", their sum (969, 464), and the pairing
values 789 + 947i and 842 + 512i, whose product is 130 + 960i. The program checks the sum of the points and the
product in F_1019(i).
"""

from mhb.figlib import figure, tint

p = 1019


def add(P, Q):
    (x1, y1), (x2, y2) = P, Q
    lam = (y2 - y1) * pow(x2 - x1, -1, p) % p
    x3 = (lam * lam - x1 - x2) % p
    return x3, (lam * (x1 - x3) - y1) % p


def mul2(u, v):
    return (u[0] * v[0] - u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0]) % p


S1, S2 = (493, 621), (406, 115)
for x, y in (S1, S2, (568, 136)):
    assert (y * y - x ** 3 - x) % p == 0
AGG = add(S1, S2)
assert AGG == (969, 464)
assert mul2((789, 947), (842, 512)) == (130, 960)

ALT = ("Two boxes on the left: signer 1 with the message buy and the signature (493, 621), signer 2 with the message "
       "sell and the signature (406, 115). Arrows from both meet in a plus sign, and an arrow leads to the aggregate "
       "(969, 464). Below, one check: e(sigma, P0) equals e(H(m_1), pk_1) times e(H(m_2), pk_2), that is "
       "130 + 960i = (789 + 947i)(842 + 512i).")


def box(c, x0, x1, y0, y1, on=False):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent" if on else "muted",
              fill=tint("accent", 0.85) if on else "white", width=0.7)


@figure("c9-dsig-aggregate", size=(4.6, 2.5), aspect="auto", alt=ALT)
def aggregate(c):
    c.view(-0.2, 12.2, -2.4, 4.4)
    rows = [(3.2, "1", "buy", S1), (1.0, "2", "sell", S2)]
    for y, k, m, s in rows:
        box(c, 0.0, 4.2, y - 0.7, y + 0.7)
        c.text((2.1, y + 0.3), f"signer {k}: {m}", pos="center", size="footnotesize")
        c.label((2.1, y - 0.3), rf"\sigma_{k} = ({s[0]}, {s[1]})", pos="center", size="footnotesize")
        c.arrow((4.3, y), (5.8, 2.1 + 0.25 * (1 if y > 2 else -1)), color="ink", width=0.6)
    c.circle((6.1, 2.1), 0.32, color="accent", fill="white")
    c.label((6.1, 2.1), "+", pos="center", size="footnotesize", color="accent")
    c.arrow((6.45, 2.1), (7.6, 2.1), color="accent", width=0.7)
    box(c, 7.7, 12.0, 1.4, 2.8, on=True)
    c.text((9.85, 2.4), "aggregate", pos="center", size="footnotesize")
    c.label((9.85, 1.8), rf"\sigma = ({AGG[0]}, {AGG[1]})", pos="center", size="footnotesize")
    c.label((6.0, -0.85), r"\hat e(\sigma, P_0) = \hat e(H(m_1), pk_1)\, \hat e(H(m_2), pk_2)", pos="center",
            size="footnotesize")
    c.label((6.0, -1.75), r"130 + 960i = (789 + 947i)(842 + 512i)", pos="center", size="footnotesize",
            color="accent")
