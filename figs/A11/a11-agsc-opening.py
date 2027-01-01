"""A11, Chapter 1, fig:agsc-opening. The group mu_p: one point over a field, and a tangent direction over k[eps].

The program checks, for p = 2, 3, 5, 7 and every c in F_p, that 1 + c eps is a point of mu_p over F_p[eps], that is
(1 + c eps)^p = 1, and that 1 is the only solution of x^p = 1 in F_p.
"""

from mhb.figlib import FULL, figure


def dual_mul(u, v, p):
    """The product of a + b eps and a' + b' eps in F_p[eps], with eps^2 = 0."""
    return ((u[0] * v[0]) % p, (u[0] * v[1] + u[1] * v[0]) % p)


def dual_pow(u, n, p):
    r = (1, 0)
    for _ in range(n):
        r = dual_mul(r, u, p)
    return r


for p in (2, 3, 5, 7):
    assert all(dual_pow((1, c), p, p) == (1, 0) for c in range(p))
    assert [x for x in range(p) if pow(x, p, p) == 1 % p] == [1]

ALT = ("One black dot, labelled 1, on the left. A thick coloured arrow starts at the dot and goes to the right. The "
       "label above the arrow says that it holds the points 1 + c epsilon for c in k. The text below the dot says that "
       "mu_p(k) is the set with the one element 1.")

L = 2.6   # the length of the thick arrow


@figure("a11-agsc-opening", size=(FULL * 0.62, 1.2), alt=ALT)
def opening(c):
    c.arrow((0, 0), (L, 0), color="accent", width=2.4)
    c.point((0, 0), r=2.4)
    c.label((0, 0), "1", pos="left", gap=5)
    c.label((L / 2, 0.08), r"\{1 + c\varepsilon : c \in k\}", pos="above", color="accent")
    c.label((0.1, -0.12), r"\mu_p(k) = \{1\}", pos="below right")
