"""P1, Chapter 5, fig:dl-binomial-shapes. Binomial probability mass functions.

Panel (a): Bin(10, p) for p = 0.1, 0.5 and 0.8, as three groups of thin bars side by side. Panel (b): Bin(n, 0.3) for
n = 10, 30 and 100, as dots joined by lines, with the mode floor((n+1)p). The program checks the modes and the sums.
"""

from math import comb, floor

from mhb.figlib import FULL, figure, style, tint


def binom(n, p):
    return [comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)]


A = {p: binom(10, p) for p in (0.1, 0.5, 0.8)}
B = {n: binom(n, 0.3) for n in (10, 30, 100)}
for p, b in A.items():
    assert abs(sum(b) - 1) < 1e-12 and max(range(11), key=b.__getitem__) == floor(11 * p)
for n, b in B.items():
    assert abs(sum(b) - 1) < 1e-12 and max(range(n + 1), key=b.__getitem__) == floor((n + 1) * 0.3)

ALT = ("Two panels. (a) Three groups of bars over 0 to 10: for p = 0.1 the bars are high near 1, for p = 0.5 they "
       "are symmetric around 5, for p = 0.8 they are high near 8. (b) Three curves of dots over 0 to 45 for p = 0.3: "
       "for n = 10 a tall narrow peak at 3, for n = 30 a lower peak at 9, for n = 100 a low wide bell at 30.")

SHADES = {0.1: 0.35, 0.5: 0.6, 0.8: 0.85}
OFF = {0.1: -0.25, 0.5: 0.0, 0.8: 0.25}
H = 4.0


@figure("p1-binomial-shapes", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def shapes(a, b):
    for p, ps in A.items():
        for k, q in enumerate(ps):
            x = k + OFF[p]
            a.polygon([(x - 0.11, 0), (x + 0.11, 0), (x + 0.11, q * H), (x - 0.11, q * H)],
                      fill=tint("accent", SHADES[p]), color="ink", width=style.GRID)
    a.axes(-0.6, 10.6, 0, 0.42 * H, xlabel="k", ylabel="", xticks=[0, 2, 4, 6, 8, 10], yticks=[0.2 * H, 0.4 * H],
           yticklabels=["0.2", "0.4"], origin=(-0.6, 0), zero="")
    a.label((1, A[0.1][1] * H), r"p = 0.1", pos="above right", size="scriptsize")
    a.label((5, A[0.5][5] * H), r"p = 0.5", pos="above", size="scriptsize")
    a.label((8, A[0.8][8] * H), r"p = 0.8", pos="above", size="scriptsize")
    a.caption = r"$n = 10$"
    K = 46
    styles = {10: ("accent", "solid"), 30: ("muted", "solid"), 100: ("ink", "dashed")}
    for n, ps in B.items():
        col, dash = styles[n]
        pts = [(k, ps[k] * 10) for k in range(min(n, K) + 1)]
        b.polyline(pts, color=col, width=style.GRID, dash=dash)
        for pt in pts:
            b.point(pt, color=col, r=1.1)
    b.axes(0, K, 0, 2.9, xlabel="k", ylabel="", xticks=[0, 10, 20, 30, 40], yticks=[1, 2],
           yticklabels=["0.1", "0.2"], zero="")
    b.label((3, B[10][3] * 10), r"n = 10", pos="right", size="scriptsize")
    b.label((9, B[30][9] * 10), r"n = 30", pos="above right", size="scriptsize")
    b.label((30, B[100][30] * 10), r"n = 100", pos="above", size="scriptsize")
    b.caption = r"$p = 0.3$"
