"""S2, front matter (Are you ready?), fig:ready-pictures. Three pictures for the test: (a) 3 bundles of ten and 6 sticks, (b) a clock at half past 4, (c) a pencil that is 5 paper clips long.

Method: (a) three bundle()s of exactly ten and 6 loose stick()s, counted by the code (36); (b) clock() at 4:30, so the hour hand is half way from 4 to 5; (c) a pencil 5 clip lengths long over a row of 5 clips that touch end to end, the first clip starting where the pencil starts.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import FILL, bundle, check, clock, stick


def clip(c, x, y, L, h):
    """A paper clip lying flat: two rounded loops, one inside the other."""
    c.rounded_rect(x, y, x + L, y + h, h / 2, color="ink", width=0.6)
    c.rounded_rect(x + 0.12 * L, y + 0.18 * h, x + 0.9 * L, y + 0.82 * h, 0.32 * h, color="ink", width=0.6)


ALT = ("Three pictures side by side. (a) Sticks: 3 bundles of ten and 6 loose sticks. (b) A clock: the long hand "
       "points to the 6 and the short hand is half way between the 4 and the 5. (c) A pencil and clips: a pencil "
       "over a row of 5 paper clips end to end, as long as the row.")


@figure("s2-ready-pictures", size=(FULL, 1.55), panels=3, ratios=(1.25, 0.8, 1.35), alt=ALT)
def ready(a, b, c):
    for p in (a, b, c):
        kid(p)
    x, n = 0.0, 0
    for _ in range(3):
        x += bundle(a, x, 0.0, 1.8) + 0.22
        n += 10
    for k in range(6):
        stick(a, x + 0.12 + k * 0.24, 0.0, 1.8)
        n += 1
    check("sticks", n, 36)
    a.caption = "sticks"
    clock(b, 4, 30, r=1.0, size="scriptsize")
    b.caption = "a clock"
    L, clips = 0.9, 5
    px1 = clips * L
    c.polygon([(0, 0.9), (px1 - 0.45, 0.9), (px1, 1.05), (px1 - 0.45, 1.2), (0, 1.2)], color="ink", width=0.8,
              fill=FILL)
    c.polygon([(px1 - 0.12, 1.01), (px1, 1.05), (px1 - 0.12, 1.09)], color=None, fill="ink")
    c.segment((px1 - 0.45, 0.9), (px1 - 0.45, 1.2), color="ink", width=0.5)
    for k in range(clips):
        clip(c, k * L, 0.2, L, 0.32)
    check("clips", clips, 5)
    c.caption = "a pencil and clips"
