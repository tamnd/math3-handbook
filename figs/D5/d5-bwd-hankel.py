"""D5, Chapter 8, fig:bwd-hankel. The Hankel matrix H_3 of a word of RS_16[15, 9] with two errors, and its factors.

The program takes errors at two positions, computes the syndromes in F_16 with alpha^4 = alpha + 1, checks the product
H_3 = V D V^T, and checks det H_3 = 0 and det H_2 != 0.
"""

from mhb.figlib import FULL, figure

EXP = [1]
for _ in range(14):
    a = EXP[-1] << 1
    EXP.append(a ^ 0b10011 if a & 16 else a)
LOG = {a: e for e, a in enumerate(EXP)}


def mul(a, b):
    return EXP[(LOG[a] + LOG[b]) % 15] if a and b else 0


def product(a, b):
    out = [[0] * len(b[0]) for _ in a]
    for i, row in enumerate(a):
        for j in range(len(b[0])):
            for k, u in enumerate(row):
                out[i][j] ^= mul(u, b[k][j])
    return out


ERR = {3: 5, 7: 0}  # position: exponent of the value
S = [0] * 7
for j in range(1, 7):
    for i, v in ERR.items():
        S[j] ^= EXP[(v + i * j) % 15]
H = [[S[i + j + 1] for j in range(3)] for i in range(3)]
V = [[EXP[i * r % 15] for i in ERR] for r in range(3)]
D = [[EXP[(v + i) % 15] if a == b else 0 for b in range(2)] for a, (i, v) in enumerate(ERR.items())]
VT = [list(r) for r in zip(*V)]
assert product(product(V, D), VT) == H
assert mul(H[0][0], H[1][1]) != mul(H[0][1], H[1][0])
minors = [mul(H[1][a], H[2][b]) ^ mul(H[1][b], H[2][a]) for a, b in ((1, 2), (0, 2), (0, 1))]
assert mul(H[0][0], minors[0]) ^ mul(H[0][1], minors[1]) ^ mul(H[0][2], minors[2]) == 0


def rows(m):
    return "; ".join(" ".join("empty" if a == 0 else str(LOG[a]) for a in r) for r in m)


ALT = (f"Four matrices of cells with exponents. H 3 has the rows {rows(H)}, and its upper left 2 by 2 block is shaded. "
       f"It is equal to the product of V 3 with the rows {rows(V)}, of D with the rows {rows(D)}, and of the transpose "
       "of V 3.")


@figure("d5-bwd-hankel", size=(FULL, 1.9), alt=ALT)
def draw(c):
    x = 0.0
    for name, m, after in (("H_3", H, "="), ("V_3", V, r"\cdot"), ("D", D, r"\cdot"), (r"V_3^{\mathsf{T}}", VT, "")):
        h, w = len(m), len(m[0])
        top = h / 2
        if name == "H_3":
            c.region([(0, top), (2, top), (2, top - 2), (0, top - 2)], color="accent")
        for i, row in enumerate(m):
            for j, a in enumerate(row):
                c.polygon([(x + j, top - i), (x + j + 1, top - i), (x + j + 1, top - i - 1), (x + j, top - i - 1)],
                          color="muted", width=0.5)
                if a:
                    c.label((x + j + 0.5, top - i - 0.5), str(LOG[a]), pos="center", size="footnotesize", gap=0)
        c.label((x + w / 2, -2.0), name, pos="center", size="footnotesize", gap=0)
        x += w
        if after:
            c.label((x + 0.5, 0), after, pos="center", gap=0)
        x += 1.0
