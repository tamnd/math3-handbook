"""S22, Chapter 5, fig:zsc-qq (05-zsc-checking.md).

Normal percentile plots of the invented lists of Chapter 4. The value in place i of the ordered list (n = 20) is
plotted against the normal percentile z with the area (i - 0.5)/20 to its left. Heights: the points lie close to a
line. Waiting times: the points bend upward on the right, the sign of a long right tail.
"""
from mhb.figlib import FULL, figure

from s22_zsc_draw import HEIGHTS, WAITS, mean_sd, zq

N = 20
ZS = [zq((i - 0.5) / N) for i in range(1, N + 1)]
assert abs(ZS[0] + 1.96) < 5e-3 and abs(ZS[-1] - 1.96) < 5e-3


def panel(c, xs, lo, hi, yticks, sy):
    m, s = mean_sd(xs)
    c.axes(-2.4, 2.4, 0, (hi - lo) * sy, xlabel="z", ylabel="", xticks=[-2, -1, 0, 1, 2],
           yticks=[(y - lo) * sy for y in yticks], yticklabels=[str(y) for y in yticks], origin=(-2.4, 0), zero="",
           over=0.3)
    c.segment((-2.2, (m - 2.2 * s - lo) * sy), (2.2, (m + 2.2 * s - lo) * sy), color="muted", width=0.6)
    for z, x in zip(ZS, sorted(xs)):
        c.point((z, (x - lo) * sy), r=1.8)


@figure("s22-zsc-qq", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt="Two scatter plots with the normal percentile z from minus 2 to 2 across and the data value up. (a) Heights from 155 to 190 cm: the 20 points lie close to a straight line. (b) Waiting times from 0 to 35 minutes: the points are flat on the left and rise steeply on the right, curving away from the straight line.")
def qq(a, b):
    panel(a, HEIGHTS, 150, 192, [150, 160, 170, 180, 190], 0.1)
    a.caption = "heights, cm"
    panel(b, WAITS, -10, 36, [-10, 0, 10, 20, 30], 0.1)
    b.caption = "waiting times, minutes"
