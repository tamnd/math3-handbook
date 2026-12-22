"""S3, front matter (How to use this book), fig:s3-things. Things to have at hand: counters on plates, squared paper with an array, a die, cards with numbers, coins and a ruler.

Method: the kit draws each thing at a computed place on two rows: three group()s of 4 counters (12 in all), a sheet of squared paper with a block of squares() of 3 by 4 on it, a die() of the school kit showing 5, four cards 3, 7, 4 and 9, one coin() of each value 1, 2, 5 and 10, and a ruler() from 0 to 4 cm. The code checks the counts.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import die, kid

from s3kit import check, coin, group, ruler, squares


ALT = ("Six things in two rows, each with its name under it. Top row: counters, 3 plates with 4 counters each; "
       "squared paper with a block of 3 rows of 4 squares; a die showing 5. Bottom row: cards 3, 7, 4 and 9; coins "
       "1, 2, 5 and 10; a ruler from 0 to 4.")


@figure("s3-things-to-have", size=(FULL, 2.9), alt=ALT)
def things(c):
    kid(c)
    # top row: counters on plates, squared paper, a die
    n = 0
    for k in range(3):
        group(c, (0.6 + k * 1.35, 0.7), 4, r=0.55)
        n += 4
    check("counters", n, 12)
    c.text((1.95, -0.45), "counters", size="large")
    px0, px1, py0, py1 = 4.6, 7.6, -0.1, 1.7
    c.polygon([(px0, py0), (px1, py0), (px1, py1), (px0, py1)], color="ink", width=0.8, fill="white")
    k = px0 + 0.3
    while k < px1 - 0.01:
        c.segment((k, py0), (k, py1), color="light", width=0.3)
        k += 0.3
    k = py0 + 0.3
    while k < py1 - 0.01:
        c.segment((px0, k), (px1, k), color="light", width=0.3)
        k += 0.3
    w, h = squares(c, 3, 4, at=(px0 + 0.9, py1 - 0.6), u=0.3)
    check("squares", round(w / 0.3) * round(h / 0.3), 12)
    c.text(((px0 + px1) / 2, -0.45), "squared paper", size="large")
    die(c, 5, at=(9.3, 0.75), size=1.1)
    c.text((9.3, -0.45), "a die", size="large")
    # bottom row: cards, coins, ruler
    y = -3.0
    for k, v in enumerate((3, 7, 4, 9)):
        x = 0.1 + k * 0.85
        c.rounded_rect(x, y + 0.0, x + 0.7, y + 1.0, 0.08, color="ink", width=0.8, fill="white")
        c.label((x + 0.35, y + 0.5), str(v), pos="center", size="Large", math=False)
    c.text((1.7, y - 0.45), "cards", size="large")
    for xx, v in zip((4.4, 5.35, 6.35, 7.4), (1, 2, 5, 10)):
        coin(c, (xx, y + 0.45), v, size="small")
    c.text((5.9, y - 0.45), "coins", size="large")
    ruler(c, 4, at=(8.5, y), unit=0.62, h=0.8, size="scriptsize")
    c.text((9.75, y - 0.45), "ruler", size="large")
