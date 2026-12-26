"""C9, Chapter 10, fig:latw-regev. The decryption value c of Regev's scheme in 10000 runs.

n = 4, m = 80, q = 521, errors uniform on {-1, 0, 1}, as in the Go test of Section 10.6, but with Python's
generator (seed 521): each run draws a fresh key, a random bit mu and a fresh ciphertext, and computes
c = v - <s, u> mod q in the range -260, ..., 260. The program asserts that every run decrypts right, that the
noise E = c - mu (q - 1)/2 (mod q, centred) is the sum of the errors over the chosen columns, and that
max |E| < q/4 - 1/4 = 130, with a margin: max |E| <= 30 (it is 20). The histogram has bins of width 4.
"""

import random

from mhb.figlib import figure, style

N, M, Q = 4, 80, 521
HALF = (Q - 1) // 2


def centred(x):
    x %= Q
    return x - Q if x > Q // 2 else x


rng = random.Random(521)
RUNS = []
MAXE = 0
for _ in range(10000):
    s = [rng.randrange(Q) for _ in range(N)]
    a = [[rng.randrange(Q) for _ in range(M)] for _ in range(N)]
    e = [rng.randrange(3) - 1 for _ in range(M)]
    b = [(sum(s[i] * a[i][j] for i in range(N)) + e[j]) % Q for j in range(M)]
    mu = rng.randrange(2)
    x = [rng.randrange(2) for _ in range(M)]
    u = [sum(a[i][j] for j in range(M) if x[j]) % Q for i in range(N)]
    v = (sum(b[j] for j in range(M) if x[j]) + mu * HALF) % Q
    c = centred(v - sum(si * ui for si, ui in zip(s, u)))
    big_e = centred(c - mu * HALF)
    assert big_e == sum(e[j] for j in range(M) if x[j])
    assert (0 if 4 * abs(c) < Q else 1) == mu
    MAXE = max(MAXE, abs(big_e))
    RUNS.append((mu, c))
assert MAXE <= 30

W = 4


def hist(mu):
    h = {}
    for m, c in RUNS:
        if m == mu:
            k = (c + 261) // W
            h[k] = h.get(k, 0) + 1
    return h


H0, H1 = hist(0), hist(1)
TOP = max(max(H0.values()), max(H1.values()))
assert TOP < 1700

ALT = ("A histogram over the values of c from -260 to 260. A tall dark peak sits at 0, for the bit 0. Two accent "
       "half peaks sit at the two ends, near -260 and near 260, for the bit 1. Dashed lines at -130 and 130 lie in "
       "the empty space between them.")


@figure("c9-latw-regev", size=(4.6, 2.3), aspect="auto", alt=ALT)
def regev(c):
    c.axes(-275, 275, 0, 1750, xlabel="c", ylabel="", xticks=(-260, -130, 0, 130, 260),
           xticklabels=("-260", "-130", "0", "130", "260"), yticks=(500, 1000, 1500), origin=(-275, 0), zero="", over=12)
    for h, color in ((H0, "ink"), (H1, "accent")):
        for k, n in h.items():
            x0 = k * W - 261
            c.polygon([(x0, 0), (x0 + W, 0), (x0 + W, n), (x0, n)], fill=color, color=color, width=0.2)
    for x in (-Q / 4, Q / 4):
        c.segment((x, 0), (x, 1700), color="muted", width=style.CTRL, dash="dashed")
    c.label((0, TOP), r"\mu = 0", pos="right", size="footnotesize", gap=6)
    c.label((-255, 800), r"\mu = 1", pos="right", color="accent", size="footnotesize", gap=6)
    c.label((255, 800), r"\mu = 1", pos="left", color="accent", size="footnotesize", gap=6)
