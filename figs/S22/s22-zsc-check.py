"""S22, Chapter 5, fig:zsc-check (05-zsc-checking.md).

The quartiles and the median of the invented lists of Chapter 4 (by the rule of S13) beside the values that a normal
list with the same mean and SD would have: mean - 0.674 SD, mean, mean + 0.674 SD. Heights: 165.5, 170, 175 against
165.5, 170.5, 175.5. Waiting times: 4.5, 6.5, 13 against 4.5, 10, 15.5.
"""
from mhb.figlib import FULL, figure

from s22_zsc_draw import HEIGHTS, WAITS, mean_sd, quartiles, zq

Q3 = zq(0.75)
MH, SH = mean_sd(HEIGHTS)
MW, SW = mean_sd(WAITS)
assert quartiles(HEIGHTS) == (165.5, 170, 175) and quartiles(WAITS) == (4.5, 6.5, 13)
assert abs(MH - Q3 * SH - 165.5) < 0.05 and abs(MH + Q3 * SH - 175.5) < 0.05
assert abs(MW - Q3 * SW - 4.5) < 0.05 and abs(MW + Q3 * SW - 15.5) < 0.05
H = 0.3


def box(c, q, y, color, k):
    q1, m, q3 = q
    c.polygon([(q1, y - H), (q3, y - H), (q3, y + H), (q1, y + H)], fill=k, color=color, width=0.7)
    c.segment((m, y - H), (m, y + H), color=color, width=1.2)


def panel(c, xs, m, s, lo, hi, ticks):
    c.axes(lo, hi, 0, 2.2, xlabel="", ylabel="", xticks=ticks, yticks=(), origin=(lo, 0), zero="", over=0.5)
    box(c, quartiles(xs), 1.6, "ink", None)
    box(c, (m - Q3 * s, m, m + Q3 * s), 0.7, "accent", None)
    c.text((hi, 1.6), "data", pos="right", size="footnotesize")
    c.text((hi, 0.7), "normal", pos="right", size="footnotesize", color="accent")


@figure("s22-zsc-check", size=(FULL, 1.6), panels=2, share=False, aspect="auto", alt="Two panels, each with two boxes from the lower quartile to the upper quartile with a line at the middle. (a) Heights: the data box from 165.5 to 175 with the median 170 almost matches the normal box from 165.5 to 175.5 with the mean 170.5. (b) Waiting times: the data box from 4.5 to 13 with the median 6.5 is shifted left and lopsided against the normal box from 4.5 to 15.5 with the middle at 10.")
def check(a, b):
    panel(a, HEIGHTS, MH, SH, 160, 180, [160, 165, 170, 175, 180])
    a.caption = "heights, cm"
    panel(b, WAITS, MW, SW, 0, 20, [0, 5, 10, 15, 20])
    b.caption = "waiting times, minutes"
