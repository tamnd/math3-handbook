"""N1, Chapter 4, fig:ser-p-series-map. The p-series: the partial sums for three values of p, and the map of p.

(a) The partial sums of 1/k^p for p = 1/2, 1 and 2, for n up to 40. For p = 2 they stay below 2 (they tend to
pi^2/6, about 1.645); for p = 1 they grow like ln n; for p = 1/2 like 2 sqrt n. (b) The line of p: the series
diverges for p <= 1 and converges for p > 1, with the open end at 1 on the side of convergence. The program checks
the values s_40 that the caption gives.
"""

import math

from mhb.figlib import FULL, figure, style

N = 40


def partial(p, n):
    s, out = 0.0, []
    for k in range(1, n + 1):
        s += k ** -p
        out.append((k, s))
    return out


S = {p: partial(p, N) for p in (0.5, 1.0, 2.0)}
assert 1.62 < S[2.0][-1][1] < math.pi ** 2 / 6 and 4.27 < S[1.0][-1][1] < 4.28 and 11.2 < S[0.5][-1][1] < 11.3


@figure("n1-p-series-map", size=(FULL, 2.3), panels=2, share=False, aspect="auto", ratios=(1.25, 1), alt="On the left, the partial sums of three p-series: for p = 1/2 they climb fast, for p = 1 they climb slowly, and for p = 2 they level off below 2. On the right, a line of p is split at 1: up to 1 and at 1 the series diverges, to the right of 1 it converges.")
def p_series_map(a, b):
    a.axes(0, N + 1, 0, 6.2, xlabel="n", ylabel="s_n", xticks=[0, 10, 20, 30, 40], yticks=[0, 2, 4, 6])
    for p, color, dash, name in ((0.5, "ink", "dashed", "p = 1/2"), (1.0, "muted", "solid", "p = 1"),
                                 (2.0, "accent", "solid", "p = 2")):
        pts = [(k, s) for k, s in S[p] if s <= 6.2]
        c_w = style.CURVE if color == "accent" else style.VECTOR
        a.polyline(pts, color=color, width=c_w, dash=dash)
        a.label(pts[-1], name, pos="above left" if p == 0.5 else "above", color=color, size="footnotesize")
    a.caption = "partial sums"
    b.number_line(0, 3, step=1, y=0)
    b.segment((-0.3, 0.0), (1.0, 0.0), color="ink", width=2.2)
    b.segment((1.0, 0.0), (3.3, 0.0), color="accent", width=2.2)
    b.point((1.0, 0.0), color="ink", r=2.4)
    b.text((0.35, 0.35), "diverges", size="footnotesize")
    b.text((2.15, 0.35), "converges", size="footnotesize", color="accent")
    b.label((1.0, 0.0), "p", pos="above", size="footnotesize")
    b.view(-0.75, 3.75, -0.6, 0.8)
    b.caption = r"the line of $p$"
