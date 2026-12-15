"""S18, Chapter 3, fig:rexp-ladder (01-rexp-order.md).

Bars of height 2^(k/4) at x = k/4 for k = -4 to 8. The bars at 0, 1 and 2 (heights 1, 2, 4) are in the accent.
"""
from mhb.figlib import FULL, figure

STEP = 2 ** 0.25
assert 1.189 < STEP < 1.1893 and abs(STEP ** 4 - 2) < 1e-12
bars = [(k / 4, 2 ** (k / 4)) for k in range(-4, 9)]
assert len(bars) == 13 and bars[0] == (-1, 0.5) and bars[4] == (0, 1) and bars[8] == (1, 2) and bars[12] == (2, 4)
for (x0, h0), (x1, h1) in zip(bars, bars[1:]):
    assert abs(h1 / h0 - STEP) < 1e-12
W = 0.07


@figure("s18-rexp-ladder", size=(FULL, 2.3), aspect="auto", alt="Thirteen bars at x = -1, -0.75, and so on up to 2, with heights 2 to the power x. The heights grow from 0.5 to 4, each bar about 1.19 times the one before. The bars at 0, 1 and 2, with heights 1, 2 and 4, are highlighted.")
def ladder(c):
    c.axes(-1.25, 2.3, 0, 4.4, origin=(-1.25, 0), zero="", xticks=[-1, -0.5, 0, 0.5, 1, 1.5, 2], yticks=[1, 2, 3, 4])
    for k, (x, h) in zip(range(-4, 9), bars):
        hot = k % 4 == 0 and k >= 0
        col = "accent" if hot else "ink"
        c.polygon([(x - W, 0), (x + W, 0), (x + W, h), (x - W, h)], fill=None, color=col)
        c.region([(x - W, 0), (x + W, 0), (x + W, h), (x - W, h)], color=col, k=0.35 if hot else 0.15)
        if hot:
            c.label((x, h), f"{h:g}", pos="above", color="accent")
