"""D9, Chapter 5, fig:tlrn-tail. The tail W^{>k}[f] = sum over |S| > k of hat f(S)^2, for k = 0, ..., 12, of three
functions on 12 bits: the halfspace sgn(2x_1 + x_2 + ... + x_12), Tribes with four tribes of three bits, and a random
table.

The random table is the one of TestTails in examples/D9/learn: value 1 - 2 IntN(2) at x = 0, 1, ..., 4095 from Go's
rand.New(rand.NewPCG(12, 2026)). The program below repeats Go's PCG generator (math/rand/v2, with the DXSM output) in
Python, so it draws the same table. Bit i of x set means x_{i+1} = -1. The coefficients come from the fast Walsh
transform in integers. The program checks the tails for k = 0, ..., 5 against the values that TestTails prints, to
four digits, and the total influences 2.7070 and 2.0098 that the text gives.
"""

from mhb.figlib import figure, style

N = 12
M64 = (1 << 64) - 1


class PCG:
    """Go's math/rand/v2 PCG: a 128-bit LCG with the DXSM output function."""
    MUL = (2549297995355413924 << 64) | 4865540595714422341
    INC = (6364136223846793005 << 64) | 1442695040888963407

    def __init__(self, seed1, seed2):
        self.s = (seed1 << 64) | seed2

    def uint64(self):
        self.s = (self.s * self.MUL + self.INC) & ((1 << 128) - 1)
        hi, lo = self.s >> 64, self.s & M64
        hi ^= hi >> 32
        hi = (hi * 0xda942042e4dd58b5) & M64
        hi ^= hi >> 48
        return (hi * (lo | 1)) & M64


def walsh(v):
    """The integers 2^N hat f(S), S as a bit mask."""
    a = list(v)
    h = 1
    while h < len(a):
        for i in range(0, len(a), 2 * h):
            for j in range(i, i + h):
                a[j], a[j + h] = a[j] + a[j + h], a[j] - a[j + h]
        h *= 2
    return a


def sign(t):
    return 1 if t > 0 else -1


def halfspace(x):
    xs = [-1 if x >> i & 1 else 1 for i in range(N)]
    return sign(2 * xs[0] + sum(xs[1:]))


def tribes(x):
    return -1 if any(x >> (3 * g) & 7 == 7 for g in range(4)) else 1


rng = PCG(12, 2026)
RANDOM = [1 - 2 * (rng.uint64() & 1) for _ in range(1 << N)]


def tails(v):
    c = walsh(v)
    w = [0] * (N + 1)
    for s, a in enumerate(c):
        w[bin(s).count("1")] += a * a
    tot = 4**N
    assert sum(w) == tot
    inf = sum(k * wk for k, wk in enumerate(w)) / tot
    return [sum(w[k + 1:]) / tot for k in range(N + 1)], inf


FUNCS = [("halfspace", [halfspace(x) for x in range(1 << N)]), ("tribes", [tribes(x) for x in range(1 << N)]),
         ("random", RANDOM)]
TAIL = {}
for nm, v in FUNCS:
    TAIL[nm], inf = tails(v)
    if nm == "halfspace":
        assert round(inf, 4) == 2.7070
    if nm == "tribes":
        assert round(inf, 4) == 2.0098
GO = {"halfspace": [1, .3338, .3338, .2104, .2104, .1470], "tribes": [.9703, .6337, .2662, .0909, .0356, .0098],
      "random": [.9998, .9978, .9788, .9216, .8079, .6069]}
for nm in GO:
    assert all(abs(a - b) < 5e-5 for a, b in zip(TAIL[nm], GO[nm])), (nm, TAIL[nm][:6])
assert TAIL["halfspace"][1] == TAIL["halfspace"][2] and TAIL["halfspace"][12] == 0

ALT = ("A plot of the tail weight against k from 0 to 12, with the weight from 0 to 1 up. Three lines start near 1 "
       "at k = 0 and fall to 0 at k = 12. The tribes line, dashed, drops fast and is below 0.1 from k = 3 on. The "
       "halfspace line, solid, falls in steps, since it is flat from each odd k to the next even k, and it is still "
       "above 0.05 at k = 8. The random line, dotted, stays above 0.9 up to k = 3 and then falls steeply.")

STYLE = {"halfspace": ("series1", "solid"), "tribes": ("series2", "dashed"), "random": ("series3", "dotted")}


@figure("d9-tlrn-tail", size=(3.7, 2.4), aspect="auto", alt=ALT)
def tail(c):
    c.axes(0, 12, 0, 1, xlabel="k", ylabel="", xticks=range(0, 13, 2), yticks=[0.25, 0.5, 0.75, 1], over=0.5)
    for nm, v in TAIL.items():
        col, dash = STYLE[nm]
        pts = [(k, v[k]) for k in range(N + 1)]
        c.curve(pts, color=col, width=style.CURVE, dash=dash)
        c.scatter(pts, color=col, r=1.6)
    c.text((0.15, 1.12), r"$W^{>k}[f]$", pos="right", size="footnotesize")
    for i, nm in enumerate(("halfspace", "tribes", "random")):
        col, dash = STYLE[nm]
        y = 0.92 - 0.13 * i
        c.segment((8.6, y), (9.6, y), color=col, width=style.CURVE, dash=dash)
        c.text((9.8, y), nm, pos="right", size="footnotesize")
