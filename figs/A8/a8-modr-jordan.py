"""A8, Chapter 11, fig:modr-jordan. The modules J_1 to J_5 of F_5[C_5].

J_j = F_5[x]/((x - 1)^j) has the basis 1, (x - 1), ..., (x - 1)^(j-1), and x - 1 sends each basis vector to the
next. The program spins every nonzero vector of J_j under x, as alg:modr-spin does, and checks that the submodule it
spans is the span of the last d basis vectors for some d. So the submodules form a chain of j + 1 terms.
"""

import itertools

from mhb.figlib import FULL, figure

P = 5


def x_on(v):
    # x = 1 + (x - 1): v_i is the coefficient of (x - 1)^i
    return tuple((v[i] + (v[i - 1] if i > 0 else 0)) % P for i in range(len(v)))


def spin_dim(v):
    rows, w = [], v
    for _ in range(len(v)):
        rows.append(w)
        w = x_on(w)
    # the rank of rows over F_5
    m, r = [list(x) for x in rows], 0
    for col in range(len(v)):
        piv = next((i for i in range(r, len(m)) if m[i][col]), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        inv = pow(m[r][col], P - 2, P)
        m[r] = [a * inv % P for a in m[r]]
        for i in range(len(m)):
            if i != r and m[i][col]:
                m[i] = [(a - m[i][col] * b) % P for a, b in zip(m[i], m[r])]
        r += 1
    return r


for j in range(1, 6):
    for v in itertools.product(range(P), repeat=j):
        if any(v):
            first = next(i for i in range(j) if v[i])
            assert spin_dim(v) == j - first

ALT = ("Five columns of dots, of heights 1 to 5, labeled J_1 to J_5. In each column the dots are the basis vectors "
       "1, x minus 1, and so on down to the lowest power, joined by short arrows down for the action of x minus 1. "
       "Beside J_5, brackets mark its five lower segments, the nonzero submodules.")


@figure("a8-modr-jordan", size=(FULL, 2.2), alt=ALT)
def jordan(c):
    c.view(-0.6, 12.8, -0.7, 4.7)
    for j in range(1, 6):
        x = 2.4 * (j - 1)
        for i in range(j):
            y = 0.9 * (j - 1 - i)
            c.point((x, y), color="series1", r=2.2)
            c.label((x + 0.15, y), "1" if i == 0 else ("(x-1)" if i == 1 else f"(x-1)^{i}"), pos="right",
                    size="scriptsize")
            if i < j - 1:
                c.arrow((x, y - 0.12), (x, y - 0.78), color="muted", width=0.5)
        c.label((x, -0.55), f"J_{j}", pos="center", size="footnotesize")
    x5 = 2.4 * 4
    for d in range(1, 6):
        top, xb = 0.9 * (d - 1) + 0.15, x5 + 1.65 + 0.22 * d
        c.path([(xb - 0.1, -0.15), (xb, -0.15), (xb, top), (xb - 0.1, top)], color="series2", width=0.6)
    c.text((x5 + 2.3, -0.55), "submodules", size="scriptsize", color="series2")
