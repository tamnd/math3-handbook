"""G14, Chapter 6, fig:rrcv-gaps. The dimension of L(nP) for the point P at infinity of y^2 = x^5 + 1.

The functions x^i y^j have a pole of order 2i + 5j at P, and with j = 0, 1 they give one function for each order
that occurs. The program lists the orders and compares the count with n + 1 - g.
"""

from mhb.figlib import FULL, figure

G, N = 2, 6
ORDERS = sorted({2 * i + 5 * j for i in range(N) for j in (0, 1)})
DIM = [sum(1 for o in ORDERS if o <= n) for n in range(N + 1)]
GAPS = [n for n in range(1, N + 1) if n not in ORDERS]
assert DIM == [1, 1, 2, 2, 3, 4, 5] and GAPS == [1, 3]
assert all(DIM[n] == n + 1 - G for n in range(2 * G - 1, N + 1)) and DIM[2] == 2
H = 0.62                      # the height of one step

ALT = ("Seven dots over n = 0 to 6 at the heights 1, 1, 2, 2, 3, 4, 5. The dots at n = 1 and n = 3 are rings with the "
       "label gap. A dashed line goes from height 0 at n = 1 up to height 5 at n = 6, and it passes through the dots "
       "from n = 3 on.")


@figure("g14-rrcv-gaps", size=(FULL, 2.5), alt=ALT)
def gaps(c):
    c.arrow((-0.4, 0), (N + 0.8, 0), color="muted", width=0.8)
    c.arrow((0, -0.25), (0, H * 5.7), color="muted", width=0.8)
    c.label((N + 0.8, 0), "n", pos="right", size="small", color="muted")
    c.label((0, H * 5.7), r"\dim_k L(nP)", pos="above", size="small", color="muted")
    c.segment((G - 1, 0), (N + 0.45, H * (N + 0.45 + 1 - G)), color="series2", width=1.1, dash="dashed")
    c.label((5.35, H * 4.2), "n + 1 - g", pos="below right", size="small", color="series2")
    for n in range(N + 1):
        c.tick((n, 0), color="muted")
        c.label((n, -0.12), str(n), pos="below", size="footnotesize")
        y = H * DIM[n]
        if n in GAPS:
            c.point((n, y), color="series1", hollow=True, r=3.0)
            c.text((n, y + 0.1), "gap", pos="above", size="small", color="series1")
        else:
            c.point((n, y), color="series1", r=3.0)
    for d in range(1, 6):
        c.tick((0, H * d), direction=(1, 0), color="muted")
        if d > 1:
            c.label((-0.1, H * d), str(d), pos="left", size="footnotesize")
    c.label((-0.1, H), "1", pos="left", size="footnotesize")
