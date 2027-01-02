"""D6, Chapter 3, fig:hinn-bases. Three pairs of dual bases and the involution omega.

The program works in the power sum basis. It writes h_lambda and e_lambda by h_n = sum p_mu / z_mu and
e_n = sum eps_mu p_mu / z_mu, and m_lambda by inverting the matrix R of p_lambda in the m_mu (the number of maps
that fit). With <p_lambda, p_mu> = z_lambda delta it checks, for n <= 4, that h and m are dual, that p and p / z are
dual, that e and f = omega(m) are dual, and that omega maps h to e.
"""

from fractions import Fraction as Fr
from itertools import product
from math import factorial, prod

from mhb.figlib import FULL, figure, style, tint


def partitions(n, top=None):
    top = n if top is None else top
    if n == 0:
        yield ()
        return
    for k in range(min(n, top), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def z(lam):
    return prod(i ** lam.count(i) * factorial(lam.count(i)) for i in set(lam))


def eps(lam):
    return (-1) ** (sum(lam) - len(lam))


def mul(f, g):
    out = {}
    for a, x in f.items():
        for b, y in g.items():
            k = tuple(sorted(a + b, reverse=True))
            out[k] = out.get(k, 0) + x * y
    return out


def inner(f, g):
    return sum(z(k) * f[k] * g.get(k, 0) for k in f)


def omega(f):
    return {k: eps(k) * v for k, v in f.items()}


def from_parts(lam, one):
    out = {(): Fr(1)}
    for k in lam:
        out = mul(out, one(k))
    return out


def h_one(n):
    return {mu: Fr(1, z(mu)) for mu in partitions(n)}


def e_one(n):
    return {mu: Fr(eps(mu), z(mu)) for mu in partitions(n)}


def R(lam, mu):
    count = 0
    for f in product(range(len(mu)), repeat=len(lam)):
        sums = [0] * len(mu)
        for i, j in enumerate(f):
            sums[j] += lam[i]
        count += tuple(sums) == mu
    return count


def inverse(a):
    n = len(a)
    m = [[Fr(x) for x in row] + [Fr(int(i == j)) for j in range(n)] for i, row in enumerate(a)]
    for col in range(n):
        piv = next(r for r in range(col, n) if m[r][col] != 0)
        m[col], m[piv] = m[piv], m[col]
        m[col] = [x / m[col][col] for x in m[col]]
        for r in range(n):
            if r != col and m[r][col] != 0:
                m[r] = [x - m[r][col] * y for x, y in zip(m[r], m[col])]
    return [row[n:] for row in m]


for n in range(1, 5):
    P = list(partitions(n))
    Rinv = inverse([[R(l, m) for m in P] for l in P])
    mono = {mu: {P[k]: Rinv[i][k] for k in range(len(P)) if Rinv[i][k] != 0} for i, mu in enumerate(P)}
    h = {l: from_parts(l, h_one) for l in P}
    e = {l: from_parts(l, e_one) for l in P}
    for l in P:
        assert omega(h[l]) == {k: v for k, v in e[l].items() if v != 0}
        for m in P:
            d = int(l == m)
            assert inner(h[l], mono[m]) == d
            assert inner(e[l], omega(mono[m])) == d
            assert inner({l: Fr(1)}, {m: Fr(1, z(m))}) == d

W, H = 1.25, 0.42  # size of a box

ALT = ("Six boxes in two columns. The left column holds h_lambda, p_lambda and e_lambda from top to bottom, the "
       "right column m_lambda, p_lambda divided by z_lambda, and f_lambda = omega(m_lambda). A dashed line marked "
       "dual joins the two boxes of each row. On each side a double arrow marked omega joins the top box with the "
       "bottom box, and the middle row carries the note omega(p_lambda) = epsilon_lambda p_lambda.")


def box(c, x, y, text):
    c.rounded_rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, 0.08, fill=tint("accent", 0.8), color="ink",
                   width=style.CTRL)
    c.label((x, y), text, pos="center", size="small")


@figure("d6-hinn-bases", size=(FULL * 0.7, 2.4), alt=ALT)
def bases(c):
    xl, xr = 0.0, 3.4
    rows = [(1.7, "h_\\lambda", "m_\\lambda"), (0.85, "p_\\lambda", "p_\\lambda / z_\\lambda"),
            (0.0, "e_\\lambda", "f_\\lambda = \\omega(m_\\lambda)")]
    for y, a, b in rows:
        box(c, xl, y, a)
        box(c, xr, y, b)
        c.segment((xl + W / 2, y), (xr - W / 2, y), color="muted", width=style.CTRL, dash="dashed")
        c.text(((xl + xr) / 2, y + 0.13), "dual", size="footnotesize", color="muted")
    for x, side in ((xl - W / 2 - 0.25, "left"), (xr + W / 2 + 0.25, "right")):
        c.arrow((x, 1.7), (x, 0.0), both=True, color="accent", width=style.CTRL)
        c.label((x, 0.85), "\\omega", pos=side, color="accent", size="small")
    c.label(((xl + xr) / 2, 0.85 - 0.16), "\\omega(p_\\lambda) = \\varepsilon_\\lambda p_\\lambda", pos="center",
            size="footnotesize", color="muted")
