"""T6, Chapter 2, fig:clfm-tate. The two exact sequences of the proof of Tate's theorem.

The top row is 0 -> C -> C(u) -> I_G -> 0 with the splitting module C(u). The bottom row is the augmentation
sequence 0 -> I_G -> Z[G] -> Z -> 0. The third row is the composite of the two connecting maps, which is the cup
product with u. The program builds C(u) for G = C_4, C = Z and the carry cocycle of u = delta chi, and checks that
the formula tau x_s = x_{ts} - x_t + phi(t, s) is an action of G, that alpha is G-linear, and that the lift
s -> x_s of s -> s - 1 has the coboundary phi.
"""

from mhb.figlib import FULL, figure, tint

n = 4


def phi(a, b):
    # The normalized carry cocycle of u = delta chi with chi(1) = 1/n: it is 1 when a + b reaches n.
    return 1 if a + b >= n else 0


# An element of C(u) = Z + sum_{s != 0} Z x_s is a vector (c, v_1, ..., v_{n-1}); x_0 = 0.
def x(s):
    v = [0] * n
    if s % n:
        v[s % n] = 1
    return v


def add(*vs):
    return [sum(t) for t in zip(*vs)]


def scale(k, v):
    return [k * t for t in v]


def act(t, v):
    # t acts trivially on C = Z and by the formula on x_s.
    out = [v[0]] + [0] * (n - 1)
    for s in range(1, n):
        image = add(x(t + s), scale(-1, x(t)), [phi(t, s)] + [0] * (n - 1))
        out = add(out, scale(v[s], image))
    return out


def alpha(v):
    # alpha(x_s) = s - 1 in Z[G], written as a vector of coefficients of the group elements 0, ..., n-1.
    w = [0] * n
    for s in range(1, n):
        w[s] += v[s]
        w[0] -= v[s]
    return w


def shift(t, w):
    return [w[(g - t) % n] for g in range(n)]


basis = [[1] + [0] * (n - 1)] + [x(s) for s in range(1, n)]
for v in basis:
    assert act(0, v) == v
    for t in range(n):
        assert alpha(act(t, v)) == shift(t, alpha(v))
        for t2 in range(n):
            assert act(t, act(t2, v)) == act((t + t2) % n, v)
for s in range(n):
    for t in range(n):
        d = add(act(s, x(t)), scale(-1, x(s + t)), x(s))
        assert d == [phi(s, t)] + [0] * (n - 1)

ROWS = [(["0", "C", "C(u)", "I_G", "0"], r"\alpha"),
        (["0", "I_G", r"\mathbb{Z}[G]", r"\mathbb{Z}", "0"], r"\varepsilon")]
XS = [0.3, 1.6, 3.4, 5.2, 6.5]
HALF = [0.15, 0.3, 0.55, 0.3, 0.15]
YS = [2.3, 1.0]
NOTE = [r"\widehat{H}^{q}(H, C(u)) = 0", r"\widehat{H}^{q}(H, \mathbb{Z}[G]) = 0"]
CHAIN = [r"\widehat{H}^{q}(G, \mathbb{Z})", r"\widehat{H}^{q+1}(G, I_G)", r"\widehat{H}^{q+2}(G, C)"]
CX = [1.6, 6.4, 11.2]
CHALF = 1.15
CY = -0.35

ALT = ("Three rows. The first row is the exact sequence 0, C, C(u), I_G, 0, with the map alpha onto I_G; on its "
       "right: the Tate groups of C(u) over every subgroup H are 0. The second row is 0, I_G, Z[G], Z, 0, with the "
       "augmentation; on its right: the Tate groups of Z[G] over H are 0. The modules C(u) and Z[G] sit in shaded "
       "boxes. The third row is the chain of Tate groups of Z in degree q, of I_G in degree q + 1 and of C in degree "
       "q + 2, joined by the connecting maps delta I and delta C. A curved arrow below joins the first group to the "
       "last one and carries the label a maps to a cup u.")


@figure("t6-clfm-tate", size=(FULL, 2.0), alt=ALT)
def plot(c):
    c.view(0.0, 13.5, -1.55, 2.8)
    for (terms, name), y, note in zip(ROWS, YS, NOTE):
        c.rounded_rect(XS[2] - 0.75, y - 0.36, XS[2] + 0.75, y + 0.36, 0.1, color="accent", width=0.6,
                       fill=tint("accent", 0.75))
        for xx, t in zip(XS, terms):
            c.label((xx, y), t, pos="center", size="small", gap=0)
        for i in range(4):
            a, b = XS[i] + HALF[i] + 0.15, XS[i + 1] - HALF[i + 1] - 0.15
            if i == 1:
                b = XS[2] - 0.85
            if i == 2:
                a = XS[2] + 0.85
            c.arrow((a, y), (b, y), color="ink", width=0.7)
            if i == 2:
                c.label(((a + b) / 2, y + 0.3), name, pos="center", size="scriptsize", gap=0)
        c.label((7.5, y), note, pos="right", size="footnotesize", gap=0)
    for xx, t in zip(CX, CHAIN):
        c.label((xx, CY), t, pos="center", size="small", gap=0)
    for i, name in enumerate([r"\delta_I", r"\delta_C"]):
        a, b = CX[i] + CHALF + 0.1, CX[i + 1] - CHALF - 0.1
        c.arrow((a, CY), (b, CY), color="ink", width=0.7)
        c.label(((a + b) / 2, CY + 0.3), name, pos="center", size="scriptsize", gap=0)
    pts = [(CX[0], CY - 0.35), (CX[0] + 0.6, CY - 0.95), (CX[2] - 0.6, CY - 0.95), (CX[2], CY - 0.4)]
    c.polyline(pts[:3], color="accent", width=0.7)
    c.arrow(pts[2], pts[3], color="accent", width=0.7)
    c.label(((CX[0] + CX[2]) / 2, CY - 1.2), r"a \mapsto a \cup u", pos="center", size="footnotesize", gap=0)
