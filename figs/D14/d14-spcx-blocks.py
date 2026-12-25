"""D14, Chapter 3, fig:spcx-blocks. The way of a head over the blocks of a tape, in seven intervals.

The program checks that the head starts the intervals in the blocks of the example and never leaves the three blocks around.
"""

from mhb.figlib import WIDE, figure, tint

B = 4
WAY = [0, -1, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0, -1]
assert len(WAY) == 7 * B + 1 and all(abs(p - q) <= 1 for p, q in zip(WAY, WAY[1:]))
START = [WAY[B * i] // B for i in range(7)]
assert START == [0, 0, 1, 2, 2, 1, 0]
for i, q in enumerate(START):
    assert all(q - 1 <= p // B <= q + 1 for p in WAY[B * i:B * i + B + 1])
    if i:
        assert abs(q - START[i - 1]) <= 1

ALT = ("A strip of tape with the five blocks -1 to 3 of four cells from left to right, and time from 0 to 28 steps "
       "downward, cut into the intervals 1 to 7. In each interval three blocks are shaded: -1 to 1 in the intervals 1, 2 "
       "and 7, 0 to 2 in the intervals 3 and 6, and 1 to 3 in the intervals 4 and 5. A line for the head goes from the "
       "block 0 first a little to the left, then to the right to the block 2, and back to the block -1. It stays in the "
       "shaded blocks. A dot marks the start of each interval.")


@figure("d14-spcx-blocks", size=(WIDE, 2.7), aspect="auto", alt=ALT)
def blocks(c):
    x0, x1 = -B, 4 * B
    for i, q in enumerate(START):
        y = -B * i
        c.polygon([((q - 1) * B, y), ((q + 2) * B, y), ((q + 2) * B, y - B), ((q - 1) * B, y - B)], color=None,
                  fill=tint("accent", 0.72))
        c.label((x0 - 0.7, y - B / 2), str(i + 1), pos="center", size="footnotesize")
    for x in range(x0, x1 + 1):
        if x % B:
            c.segment((x, 0), (x, -7 * B), color="light", width=0.3)
    for i in range(8):
        c.segment((x0, -B * i), (x1, -B * i), width=0.4, color="muted")
    for q in range(-1, 5):
        c.segment((q * B, 0), (q * B, -7 * B), width=0.9)
    for q in range(-1, 4):
        c.label((q * B + B / 2, 1.4), str(q), pos="center", size="footnotesize")
    c.text((x1 + 0.4, 1.4), "block", pos="right", size="footnotesize")
    c.text((x0 - 0.7, 1.4), "interval", pos="center", size="footnotesize")
    c.path([(p + 0.5, -t) for t, p in enumerate(WAY)], width=1.3)
    for i in range(7):
        c.point((WAY[B * i] + 0.5, -B * i), r=2.0)
