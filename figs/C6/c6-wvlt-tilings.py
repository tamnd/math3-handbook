"""C6, Chapter 7, fig:wvlt-tilings. Three ways to cover the plane of time and frequency by boxes of the same area.

Each panel covers the square [0, 8] x [0, 8] by 16 boxes of the area 4. Left: 16 columns of the width 1/2. Middle: 2
x 2 boxes. Right: rows of the heights 4, 2, 1, 1/2 with boxes of the widths 1, 2, 4, 8, and one box of the height 1/2
for the averages. The program checks the areas and the number of the boxes.
"""

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

S = 8
SAMPLES = [(k / 2, 0, 0.5, S) for k in range(16)]
GABOR = [(2 * i, 2 * j, 2, 2) for j in range(4) for i in range(4)]
WAVES = [(k * w, h, w, h) for w, h in ((1, 4), (2, 2), (4, 1), (8, 0.5)) for k in range(S // w)] + [(0, 0, 8, 0.5)]
for boxes in (SAMPLES, GABOR, WAVES):
    assert len(boxes) == 16 and all(w * h == 4 for _, _, w, h in boxes) and sum(w * h for _, _, w, h in boxes) == S * S

ALT = ("Three squares, each cut into 16 boxes of the same area. Left: narrow columns over the whole height. Middle: "
       "four rows of four equal squares. Right: a top row of eight narrow high boxes, then four boxes of twice the "
       "width and half the height, then two, then two flat boxes over the whole width. One box in the "
       "left square, one in the middle square and three in the right square are dark.")


@figure("c6-wvlt-tilings", size=(FULL * 0.95, 1.9), panels=3, alt=ALT)
def tilings(a, b, c):
    for p, boxes, dark in ((a, SAMPLES, (5,)), (b, GABOR, (6,)), (c, WAVES, (2, 10, 13))):
        for k, (x, y, w, h) in enumerate(boxes):
            p.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, color="ink", width=0.5,
                   fill=tint("accent", 0.35) if k in dark else tint("accent", 0.92), layer=1)
        p.arrow((0, 0), (S + 1, 0), width=0.5, label="x", pos="below")
        p.arrow((0, 0), (0, S + 1), width=0.5, label=r"\xi", pos="left")
