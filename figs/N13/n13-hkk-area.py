"""N13, Chapter 12, fig:hkk-area. The area of the tree of Perron for k = 2 to 10 and the bound of the theorem.

The program computes the areas by horizontal lines. It checks the values of the table of ex:hkk-bound and that the area for the
ratios (k+2-i)/(k+3-i) is 2/(k+2).
"""

from mhb.figlib import FULL, figure


def moves(ratios):
    n = 2 ** len(ratios)
    move, base, size = [0.0] * n, 1 / n, 1
    for a in ratios:
        for left in range(0, n, 2 * size):
            s = left / n + base - 2 * (1 - a) * base - (left + size) / n
            for j in range(left + size, left + 2 * size):
                move[j] += s
        base, size = 2 * a * base, 2 * size
    return move


def area(ratios, lines=600):        # in multiples of the area of the first triangle
    move, total = moves(ratios), 0.0
    n = len(move)
    for q in range(lines):
        t, end = (q + 0.5) / lines, -9.0
        for a, b in sorted(((1 - t) * j / n + t / 2 + m, (1 - t) * (j + 1) / n + t / 2 + m) for j, m in enumerate(move)):
            if b > end:
                total += b - max(a, end)
                end = b
    return 2 * total / lines


KS = range(2, 11)
BEST = {k: k ** (-1 / (2 * k - 1)) for k in KS}
BOUND = {k: BEST[k] ** (2 * k) + 2 * (1 - BEST[k]) for k in KS}
AREA = {k: area([BEST[k]] * k) for k in KS}
STEPS = {k: area([(k + 2 - i) / (k + 3 - i) for i in range(1, k + 1)]) for k in KS}
assert abs(BOUND[5] - 0.495) < 6e-4 and abs(BOUND[10] - 0.317) < 6e-4
assert abs(AREA[5] - 0.314) < 1.2e-3 and abs(AREA[10] - 0.198) < 1.2e-3
assert all(STEPS[k] <= AREA[k] + 1e-3 and AREA[k] < BOUND[k] and abs(STEPS[k] - 2 / (k + 2)) < 1.5e-3 for k in KS)

ALT = ("Three rows of points over k from 2 to 10, all falling. The highest row, of circles, goes from 0.81 to 0.32, the dark points from "
       "0.53 to 0.20, and the light points from 0.50 to 0.17 on a dashed curve.")
assert abs(BOUND[2] - 0.81) < 0.006 and abs(AREA[2] - 0.53) < 0.006


@figure("n13-hkk-area", size=(FULL * 0.85, 2.3), aspect="auto", alt=ALT)
def areas(c):
    c.axes(0, 10.4, 0, 0.8, xlabel="k", ylabel="", xticks=list(KS), yticks=[0.2, 0.4, 0.6, 0.8], over=0.03)
    c.path([(x / 20, 2 / (x / 20 + 2)) for x in range(34, 207)], color="muted", width=0.8, dash="dashed")
    for k in KS:
        c.point((k, BOUND[k]), color="ink", hollow=True, r=2.0)
        c.point((k, AREA[k]), color="accent", r=2.2)
        c.point((k, STEPS[k]), color="light", r=2.0)
    c.label((4, BOUND[4]), r"\alpha^{2k} + 2(1 - \alpha)", pos="above right", size="small", gap=4)
    c.label((10, 2 / 12), r"\frac{2}{k+2}", pos="below left", size="small", gap=4)
