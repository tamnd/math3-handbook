"""A15, Chapter 3, fig:schz-supersolvable. Six classes of finite groups, each inside the next, with an example in each gap."""

from mhb.figlib import FULL, figure, tint

RINGS = [("finite", "A_5"), ("solvable", "A_4"), ("supersolvable", "S_3"), ("nilpotent", "D_4"), ("abelian", "V_4"),
         ("cyclic", r"\mathbb{Z}/6")]
ALT = ("Six nested boxes with the names of classes of groups and one group in each. From outside to inside: finite with A5, solvable with "
       "A4, supersolvable with S3, nilpotent with D4, abelian with V4, and cyclic with the cyclic group of order 6.")


@figure("a15-schz-supersolvable", size=(FULL, 2.8), alt=ALT)
def classes(c):
    n = len(RINGS)
    for k, (word, group) in enumerate(RINGS):
        x0, y0, x1, y1 = 0.32 * k, 0.2 * k, 11.4 - 0.32 * k, 5.6 - 0.72 * k
        c.rounded_rect(x0, y0, x1, y1, 0.22, color="ink", width=0.8, fill=tint("accent", 0.95 - 0.09 * k))
        y = (y1 + (0.2 * (k + 1) + 1.0 if k == n - 1 else y1 - 0.72)) / 2 if k < n - 1 else (y0 + y1) / 2
        c.text((x0 + 0.35, y), word, pos="right")
        c.label((x1 - 0.45, y), group, pos="left")
