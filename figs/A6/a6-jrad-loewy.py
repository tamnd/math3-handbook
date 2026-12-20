"""A6, Chapter 12, fig:jrad-loewy. The layers J^i/J^(i + 1) of R = F_2[C_4], with u = g - 1.

Elements are vectors of length 4 over F_2 for c_0 + c_1 g + c_2 g^2 + c_3 g^3. The program checks that u = g + 1 has
u^4 = 0 and u^3 != 0, that the ideal (u^i) has dimension 4 - i, and that it equals J^i, the span of the products of i
elements of J = (u). So each layer has dimension 1, spanned by the image of u^i, and multiplication by u sends the
image of u^i to the image of u^(i + 1).
"""

from itertools import product

from mhb.figlib import HALF, figure

N = 4


def mul(x, y):
    z = [0] * N
    for i, j in product(range(N), repeat=2):
        z[(i + j) % N] ^= x[i] & y[j]
    return tuple(z)


def span(vs):
    out = {(0,) * N}
    for v in vs:
        out |= {tuple(a ^ b for a, b in zip(w, v)) for w in out}
    return out


R = list(product(range(2), repeat=N))
ONE, U = (1, 0, 0, 0), (1, 1, 0, 0)
pw = [ONE]
for _ in range(N):
    pw.append(mul(pw[-1], U))
assert pw[4] == (0,) * N and pw[3] == (1, 1, 1, 1)
ideal = [span([mul(pw[i], r) for r in R]) for i in range(N + 1)]
assert [len(I) for I in ideal] == [16, 8, 4, 2, 1]
J = ideal[1]
power = set(R)
for i in range(N + 1):
    assert power == ideal[i]
    power = span([mul(x, y) for x in power for y in J])

ALT = ("Four boxes stacked downward, labelled 1 bar, u bar, u squared bar and u cubed, for the layers R mod J, J mod J "
       "squared, J squared mod J cubed and J cubed. Arrows labelled times u go from each box to the one below. Each box "
       "is a copy of F 2.")

BW, BH, GAP = 1.0, 0.36, 0.3


@figure("a6-jrad-loewy", size=(HALF, 2.4), alt=ALT)
def loewy(c):
    names = [r"\bar 1", r"\bar u", r"\bar u^2", r"u^3"]
    layers = ["R/J", "J/J^2", "J^2/J^3", "J^3"]
    for i in range(N):
        y = -i * (BH + GAP)
        col = "accent" if i else "ink"
        c.region([(0, y), (BW, y), (BW, y - BH), (0, y - BH)], color=col, k=0.8 if i else 0.9, edge=col)
        c.label((BW / 2, y - BH / 2), names[i], pos="center", size="footnotesize")
        c.label((-0.2, y - BH / 2), layers[i], pos="left", size="footnotesize")
        c.label((BW + 0.2, y - BH / 2), r"\cong \mathbb{F}_2", pos="right", size="footnotesize", color="muted")
        if i < N - 1:
            c.arrow((BW / 2, y - BH - 0.03), (BW / 2, y - BH - GAP + 0.03), color="muted", width=0.6,
                    label=r"\cdot u", pos="right", at=0.5)
