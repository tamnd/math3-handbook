"""G14, Chapter 8, fig:cohb-complex. The Cech complex for a cover by three sets, and the small complex below it."""

from mhb.figlib import FULL, figure

DX = 3.6
W, H = 1.15, 0.75                     # half the size of the large boxes
w, h = 0.42, 0.32                     # half the size of the small boxes
Y = 2.7

ALT = ("Two rows. The upper row has three large boxes C^0, C^1, C^2 with arrows d from left to right. The lower row "
       "has three small boxes K^0, K^1, K^2 with arrows d from left to right. An arrow g goes up from each small box "
       "to the large box above it.")


def box(c, x, y, a, b, color, k):
    c.region([(x - a, y - b), (x + a, y - b), (x + a, y + b), (x - a, y + b)], color=color, k=k, edge=color, width=0.8)


@figure("g14-cohb-complex", size=(FULL, 2.3), alt=ALT)
def small(c):
    for i in range(3):
        x = i * DX
        box(c, x, Y, W, H, "muted", 0.88)
        box(c, x, 0, w, h, "series1", 0.8)
        c.label((x, Y), f"C^{i}", pos="center")
        c.label((x, 0), f"K^{i}", pos="center", color="series1", size="small")
        c.arrow((x, h + 0.12), (x, Y - H - 0.12), color="series2", width=1.1)
        c.label((x + 0.08, 0.5 * (h + Y - H)), "g", pos="right", color="series2", size="small")
        if i < 2:
            c.arrow((x + W + 0.12, Y), (x + DX - W - 0.12, Y), width=0.9)
            c.arrow((x + w + 0.12, 0), (x + DX - w - 0.12, 0), color="series1", width=0.9)
            c.label((x + DX / 2, Y + 0.08), "d", pos="above", size="footnotesize")
            c.label((x + DX / 2, 0.08), f"d^{i}", pos="above", size="footnotesize", color="series1")
    c.label((2 * DX + W + 0.25, Y), r"\text{flat, large}", pos="right", size="footnotesize", color="muted")
    c.label((2 * DX + W + 0.25, 0), r"\text{projective, finite}", pos="right", size="footnotesize", color="muted")
