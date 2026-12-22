"""S2, front matter (How to use this book), fig:things-to-have. Things to have at hand: base ten blocks, sticks in bundles of ten, a ruler, coins, a clock and squared paper.

Method: the kit draws each thing at a computed place on two rows: blocks() with 1 flat, 3 rods and 4 ones, two bundle()s of exactly ten sticks and 3 loose stick()s, a ruler() from 0 to 6 cm, one coin() of each value 1, 2, 5 and 10, a clock() at 3:00, and a sheet of squares with a sum in columns(). The code checks the counts.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import blocks, bundle, check, clock, coin, columns, ruler, stick


ALT = ("Six things in two rows, each with its name under it. Top row: blocks, 1 flat, 3 rods and 4 small cubes; "
       "sticks, 2 bundles of ten and 3 loose sticks; a clock showing 3 o'clock. Bottom row: a ruler from 0 to 6; "
       "coins 1, 2, 5 and 10; and squared paper with 34 plus 25 equals 59 written in columns.")


@figure("s2-things-to-have", size=(FULL, 2.9), alt=ALT)
def things(c):
    kid(c)
    # top row: blocks, sticks, clock
    w = blocks(c, 1, 3, 4, at=(0.0, 0.0), u=0.16)
    c.text((w / 2, -0.45), "blocks", size="large")
    x = w + 1.0
    n = 0
    for _ in range(2):
        x += bundle(c, x, 0.0, 1.6) + 0.18
        n += 10
    for k in range(3):
        stick(c, x + 0.1 + k * 0.22, 0.0, 1.6)
        n += 1
    check("sticks", n, 23)
    c.text((w + 1.0 + (x + 0.6 - w - 1.0) / 2, -0.45), "sticks", size="large")
    clock(c, 3, 0, at=(x + 2.6, 0.8), r=0.95, size="footnotesize")
    c.text((x + 2.6, -0.45), "clock", size="large")
    # bottom row: ruler, coins, squared paper
    y = -3.0
    ruler(c, 6, at=(0.0, y), unit=0.62, h=0.8, size="scriptsize")
    c.text((2.08, y - 0.45), "ruler", size="large")
    xs = [4.9, 5.85, 6.85, 7.9]
    for xx, v in zip(xs, (1, 2, 5, 10)):
        coin(c, (xx, y + 0.45), v, size="small")
    c.text((6.4, y - 0.45), "coins", size="large")
    px0, px1, py0, py1 = 9.0, 11.4, y - 0.2, y + 2.0
    c.polygon([(px0, py0), (px1, py0), (px1, py1), (px0, py1)], color="ink", width=0.8, fill="white")
    k = px0 + 0.3
    while k < px1 - 0.01:
        c.segment((k, py0), (k, py1), color="light", width=0.3)
        k += 0.3
    k = py0 + 0.3
    while k < py1 - 0.01:
        c.segment((px0, k), (px1, k), color="light", width=0.3)
        k += 0.3
    columns(c, ["34", "25"], "+", "59", at=(10.75, y + 1.5), cw=0.42, rh=0.55, size="large")
    c.text(((px0 + px1) / 2, y - 0.45), "squared paper", size="large")
