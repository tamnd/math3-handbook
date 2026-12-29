"""D9, Chapter 8, fig:shth-curves. The probability that G(n, p) has a triangle (panel a) and that it is connected
(panel b), against p / p_c, for n = 20, 100 and 500, where p_c is the median.

Each curve comes from 1000 samples with a fixed seed. Each pair of vertices gets a uniform label U, and G(n, p) has
the pairs with U <= p. So each sample has a first p at which the property holds (the hitting time), and the curve is
the fraction of samples whose hitting time is at most p. The program checks the ratios W(0.1)/p_c that Section 8.1
quotes: about 1.07, 0.99 and 0.94 for the triangle and 0.83, 0.62 and 0.45 for connectivity. In panel (a) it also
draws the limit 1 - 2^(-x^3), which is 1 - exp(-c^3/6) at p = c/n written with x = p/p_c.
"""

import math

import numpy as np

from mhb.figlib import figure, style

K = 1000
SIZES = (20, 100, 500)


def hits(n, k, conn, seed):
    rng = np.random.default_rng(seed)
    iu, ju = np.triu_indices(n, 1)
    out = []
    cut = 3.0 * math.log(n) / n if conn else 6.0 / n
    while len(out) < k:
        u = rng.random(len(iu))
        sel = np.nonzero(u <= cut)[0]
        order = sel[np.argsort(u[sel])]
        t = None
        if conn:
            parent = list(range(n))
            parts = n

            def find(a):
                while parent[a] != a:
                    parent[a] = parent[parent[a]]
                    a = parent[a]
                return a

            for e in order:
                a, b = find(iu[e]), find(ju[e])
                if a != b:
                    parent[a] = b
                    parts -= 1
                    if parts == 1:
                        t = u[e]
                        break
        else:
            nb = [set() for _ in range(n)]
            for e in order:
                a, b = iu[e], ju[e]
                if nb[a] & nb[b]:
                    t = u[e]
                    break
                nb[a].add(b)
                nb[b].add(a)
        if t is not None:
            out.append(t)
    return np.sort(np.array(out))


DATA = {}
for conn in (False, True):
    for n in SIZES:
        h = hits(n, K, conn, 100 * n + conn)
        pc = float(np.median(h))
        ratio = float((np.quantile(h, 0.9) - np.quantile(h, 0.1)) / pc)
        DATA[conn, n] = (h / pc, ratio)

WANT = {(False, 20): 1.07, (False, 100): 0.99, (False, 500): 0.94,
        (True, 20): 0.83, (True, 100): 0.62, (True, 500): 0.45}
for key, w in WANT.items():
    assert abs(DATA[key][1] - w) < 0.006, (key, DATA[key][1])

XMAX = 2.5


def steps(x):
    pts = [(0.0, 0.0)]
    for i, v in enumerate(x):
        if v > XMAX:
            break
        pts += [(v, i / len(x)), (v, (i + 1) / len(x))]
    pts.append((XMAX, pts[-1][1]))
    return pts


ALT = ("Two panels of curves that rise from 0 to 1 against p divided by the critical probability, from 0 to 2.5. "
       "Panel a, a triangle: the three curves for 20, 100 and 500 vertices lie close together and close to a "
       "dash-dot limit curve, and they rise over most of the range. Panel b, connected: the curve for 500 vertices is the "
       "steepest, the curve for 20 vertices the least steep, and all three pass through one half at 1.")


@figure("d9-shth-curves", size=(5.2, 2.5), panels=2, aspect="auto", alt=ALT)
def curves(a, b):
    for c, conn, cap in ((a, False, "a triangle"), (b, True, "connected")):
        c.caption = cap
        c.axes(0, XMAX, 0, 1, xlabel="p/p_c", ylabel=r"\mu_p", xticks=[0, 0.5, 1, 1.5, 2, 2.5],
               yticks=[0, 0.5, 1], over=0.1)
        for j, n in enumerate(SIZES):
            c.curve(steps(DATA[conn, n][0]), color=f"series{j + 1}", width=style.VECTOR,
                    dash=style.SERIES_DASH[j])
    a.curve([(x / 100, 1 - 2.0 ** (-(x / 100) ** 3)) for x in range(0, 251)], color="ink", width=style.CTRL,
            dash="dash dot")
    for j, (n, y) in enumerate(zip(SIZES, (0.30, 0.18, 0.06))):
        b.text((1.75, y), f"n = {n}", pos="right", color=f"series{j + 1}", size="footnotesize")
