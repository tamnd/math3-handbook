"""C13, Chapter 2, fig:rvgn-opening. (a) The chain of Section 2.1 for SplitMix64 with the seed 2026: the word B_1
gives U = 2^-53 floor(B_1 / 2^11) and E = -log(1 - U); the word B_2 gives V for the test V <= exp(-(E - 1)^2/2);
the top bit of B_3 gives the sign of Z. (b) Histograms of 10^5 normal values from three methods, each run from
SplitMix64 with the seed 2026 as in examples/C13/rng: rejection from the exponential law with a sign word, the method
of Box and Muller (both values of each pair), and the ratio of uniforms; bins of width 0.25 on [-4, 4], drawn as
step lines, against the normal density. Checked: the three words, U, E, V and Z of Section 2.1; each sample mean
lies within 4.5 standard errors of 0, and each histogram has its chi-squared statistic over the 32 bins below 80."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

MASK = (1 << 64) - 1


class SplitMix64:
    def __init__(self, seed):
        self.s = seed & MASK

    def word(self):
        self.s = (self.s + 0x9E3779B97F4A7C15) & MASK
        z = self.s
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK
        return z ^ (z >> 31)

    def uniform(self):
        return (self.word() >> 11) * 2.0 ** -53


def phi(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


g = SplitMix64(2026)
B1, B2, B3 = g.word(), g.word(), g.word()
assert (B1, B2, B3) == (0xDB9C559891948D23, 0x78BC927DED35455D, 0xAAD71E75CDE2B88E)
U = (B1 >> 11) * 2.0 ** -53
E = -math.log(1 - U)
V = (B2 >> 11) * 2.0 ** -53
BOUND = math.exp(-(E - 1) ** 2 / 2)
Z = -E if B3 >> 63 else E
assert abs(U - 0.857854223011218) < 1e-14 and abs(E - 1.950902149460213) < 1e-12
assert abs(V - 0.471627383941457) < 1e-14 and abs(BOUND - 0.636285797827559) < 1e-12
assert V <= BOUND and Z == -E

N = 10 ** 5


def by_rejection(n):
    s, out = SplitMix64(2026), []
    while len(out) < n:
        e = -math.log(1 - s.uniform())
        v = s.uniform()
        if v <= math.exp(-(e - 1) ** 2 / 2):
            out.append(-e if s.word() >> 63 else e)
    return out


def by_box_muller(n):
    s, out = SplitMix64(2026), []
    while len(out) < n:
        r = math.sqrt(-2 * math.log(1 - s.uniform()))
        t = 2 * math.pi * s.uniform()
        out += [r * math.cos(t), r * math.sin(t)]
    return out[:n]


def by_ratio(n):
    s, out, b = SplitMix64(2026), [], math.sqrt(2 / math.e)
    while len(out) < n:
        u = 1 - s.uniform()
        v = b * (2 * s.uniform() - 1)
        if v * v <= -4 * u * u * math.log(u):
            out.append(v / u)
    return out


W, LO, K = 0.25, -4.0, 32
EDGES = [LO + W * i for i in range(K + 1)]
EXPECT = [N * (0.5 * math.erfc(-EDGES[i + 1] / math.sqrt(2)) - 0.5 * math.erfc(-EDGES[i] / math.sqrt(2)))
          for i in range(K)]


def hist(xs):
    c = [0] * K
    for x in xs:
        j = math.floor((x - LO) / W)
        if 0 <= j < K:
            c[j] += 1
    return c


SAMPLES = [by_rejection(N), by_box_muller(N), by_ratio(N)]
HISTS = []
for xs in SAMPLES:
    assert len(xs) == N
    assert abs(sum(xs) / N) < 4.5 / math.sqrt(N)
    c = hist(xs)
    chi2 = sum((o - e) ** 2 / e for o, e in zip(c, EXPECT))
    assert chi2 < 80, chi2
    HISTS.append([k / (N * W) for k in c])

ALT = ("Two panels. Left: a chain of four boxes joined by arrows, from the word B1 to U = 0.8579, to E = 1.9509 "
       "and, through the test V <= exp(-(E - 1)^2/2) written on the arrow, to Z = -1.9509. Two side boxes feed the "
       "chain: B2 with V = 0.4716 points to the test, and B3 gives the sign. Right: three step histograms of normal samples from rejection, Box and Muller, and the "
       "ratio of uniforms, which lie on top of each other and on the bell curve of the normal density.")


@figure("c13-rvgn-opening", size=(FULL, 2.6), panels=2, aspect="auto", share=False, ratios=(1, 1), alt=ALT)
def draw(a, b):
    a.view(-0.2, 5.0, -0.5, 4.4)
    boxes = [(0.2, 3.5, "B_1"), (0.2, 2.4, r"U = 0.8579"), (0.2, 1.3, r"E = 1.9509"),
             (0.2, -0.3, r"Z = -1.9509")]
    for x, y, t in boxes:
        a.rounded_rect(x, y, x + 2.4, y + 0.7, 0.15, color="ink", width=style.CTRL)
        a.label((x + 1.2, y + 0.35), t, pos="center", size="footnotesize")
    for y, y2 in ((3.5, 3.1), (2.4, 2.0), (1.3, 0.4)):
        a.arrow((1.4, y), (1.4, y2), width=style.CTRL)
    a.label((1.45, 3.3), r"2^{-53} \lfloor B_1 / 2^{11} \rfloor", pos="right", size="scriptsize")
    a.label((1.45, 2.2), r"-\log(1 - U)", pos="right", size="scriptsize")
    a.rounded_rect(2.9, 0.95, 4.9, 1.65, 0.15, color="series2", width=style.CTRL)
    a.label((3.9, 1.3), r"B_2 \colon V = 0.4716", pos="center", size="scriptsize", color="series2")
    a.arrow((2.9, 1.1), (1.5, 1.1), color="series2", width=style.CTRL)
    a.label((2.2, 1.0), r"V \le e^{-(E-1)^2/2}", pos="below", size="scriptsize", color="series2")
    a.rounded_rect(2.9, -0.3, 4.9, 0.4, 0.15, color="series3", width=style.CTRL)
    a.label((3.9, 0.05), r"B_3 \colon \text{sign} -", pos="center", size="scriptsize", color="series3")
    a.arrow((2.9, 0.05), (2.6, 0.05), color="series3", width=style.CTRL)

    b.axes(-4, 4, 0, 0.45, xlabel="x", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[0.2, 0.4], over=0.2,
           origin=(-4, 0), zero="")
    for h, col in zip(HISTS, ("series1", "series2", "series3")):
        pts = []
        for i, y in enumerate(h):
            pts += [(EDGES[i], y), (EDGES[i + 1], y)]
        b.polyline(pts, color=col, width=style.CTRL)
    b.function(phi, -4, 4, color="ink", width=style.VECTOR)
    b.label((1.6, 0.30), r"\varphi", pos="right", size="footnotesize")
