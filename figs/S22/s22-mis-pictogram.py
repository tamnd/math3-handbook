"""S22, Chapter 11, fig:mis-pictogram.

Two weekly wages, 60 and 30 (the example of Huff 1954, Chapter 6). The left panel draws them as bars of one width,
with lengths 2 to 1. The right panel draws them as squares whose sides are 2 to 1, so the areas are 4 to 1.
"""
from mhb.figlib import HALF, figure

W = (60, 30)
K = W[0] / W[1]
assert K == 2 and K ** 2 == 4


@figure("s22-mis-pictogram", size=(2 * HALF, 1.9), panels=2, alt="Left: two bars of equal width with heights 2 and 1, for the wages 60 and 30. Right: two squares with sides 2 and 1 for the same wages; the larger square has four times the area of the smaller one.")
def pictogram(a, b):
    for c, wide in ((a, False), (b, True)):
        x = 0.0
        for w in W:
            h = w / 30
            s = h if wide else 0.7
            c.polygon([(x, 0), (x + s, 0), (x + s, h), (x, h)], fill="light", color="accent", width=0.8)
            c.text((x + s / 2, 0), str(w), pos="below", size="footnotesize")
            x += s + 0.6
        c.segment((-0.3, 0), (x - 0.3, 0), color="muted", width=0.5)
