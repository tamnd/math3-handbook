"""F5, Chapter 12, fig:kolm-crossing. The crossing sequences of Pal on w_011 = 011000000110.

Left: the path of the head of Pal, the palindrome machine of f5kit, one row for each step, time going down, over the
cells 0 to 12. Right: the length of the crossing sequence at each boundary b = 0, ..., 12, between the cells b - 1 and
b. The program runs crossings, the mirror of Crossings in crossing.go, and checks the 92 steps, the lengths, the 15
crossings of the middle boundary 6 and the minimum 7 in the zone from 3 to 9.
"""

from f5kit import BLANK, PAL, tape_row
from f5kolm import crossings, pal_word

from mhb.figlib import FULL, figure, tint

W = pal_word("011")
assert W == "011000000110"
SEQS, STEPS, HEADS = crossings(PAL, W)
LENS = [len(SEQS.get(b, [])) for b in range(13)]
assert STEPS == 92 and len(HEADS) == 93
assert LENS == [0, 3, 5, 7, 9, 11, 15, 12, 10, 8, 6, 4, 2] and sum(LENS) == STEPS
assert LENS[6] == 15 and min(LENS[3:10]) == 7
assert min(HEADS) == 0 and max(HEADS) == 12

ALT = ("Left: the tape 011000000110 and below it the zigzag path of the head over 92 steps, time going down: the "
       "head runs to the right end and back, the trips getting shorter. Right: a bar chart of the number of "
       "crossings at the boundaries 0 to 12: 0, 3, 5, 7, 9, 11, 15, 12, 10, 8, 6, 4, 2. The bar at the middle "
       "boundary 6 is the highest, at 15, and the zone from 3 to 9 is marked, with the lowest bar 7.")

CW, RH, DT = 0.3, 0.28, 0.024
X1, BH = 5.6, 0.14


@figure("f5-kolm-crossing", size=(FULL, 2.1), alt=ALT)
def crossing(c):
    c.view(-0.6, 10.2, -2.75, 0.45)
    tape_row(c, 0, 0.3, W + BLANK, CW, RH, size="scriptsize")
    top = 0.3 - RH - 0.05
    for b in range(13):
        c.segment((b * CW, top), (b * CW, top - DT * STEPS), color="accent" if b == 6 else "light", width=0.3)
    c.polyline([((h + 0.5) * CW, top - DT * t) for t, h in enumerate(HEADS)], color="ink", width=0.5)
    c.label((-0.1, top), "0", pos="left", size="scriptsize", color="muted")
    c.label((-0.1, top - DT * STEPS), str(STEPS), pos="left", size="scriptsize", color="muted")
    base = -2.3
    c.region([(X1 + 3 * CW - 0.1, base), (X1 + 9 * CW + 0.1, base), (X1 + 9 * CW + 0.1, base + 16 * BH),
              (X1 + 3 * CW - 0.1, base + 16 * BH)], color="muted", k=0.9)
    for b, n in enumerate(LENS):
        x = X1 + b * CW
        fill = tint("accent", 0.3) if b == 6 or (3 <= b <= 9 and n == 7) else tint("ink", 0.6)
        if n:
            c.path([(x - 0.1, base), (x + 0.1, base), (x + 0.1, base + n * BH), (x - 0.1, base + n * BH)],
                   closed=True, color=None, fill=fill)
        c.label((x, base), str(b), pos="below", size="scriptsize")
    c.segment((X1 - 0.2, base), (X1 + 12 * CW + 0.2, base), color="ink", width=0.4)
    c.label((X1 + 6 * CW, base + 15 * BH), "15", pos="above", size="scriptsize", color="accent")
    c.label((X1 + 3 * CW, base + 7 * BH), "7", pos="above", size="scriptsize", color="accent")
    c.label((X1 + 6 * CW, base + 17 * BH), r"\text{crossings at boundary } b", pos="above", size="scriptsize")
