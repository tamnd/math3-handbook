"""S22, Chapter 6, fig:crr-ecological (04-crr-limits.md).

Invented data: hours of reading a week and a vocabulary score for 8 pupils in each of 4 schools. (a) The 32 pupils,
r = 0.59. (b) The 4 school means, r = 0.96.
"""
from mhb.figlib import FULL, figure

from s22_crr_draw import corr

PUPILS = [(5, 58), (3, 38), (1, 45), (1, 32), (3, 46), (4, 37), (3, 44), (1, 50),
          (6, 74), (5, 51), (7, 54), (6, 49), (5, 61), (6, 53), (3, 56), (5, 58),
          (7, 72), (7, 64), (8, 52), (6, 57), (10, 61), (8, 68), (7, 48), (9, 58),
          (10, 54), (8, 77), (11, 54), (7, 66), (10, 67), (9, 57), (10, 76), (8, 53)]
XS = [p[0] for p in PUPILS]
YS = [p[1] for p in PUPILS]
MX = [sum(XS[8 * k:8 * k + 8]) / 8 for k in range(4)]
MY = [sum(YS[8 * k:8 * k + 8]) / 8 for k in range(4)]
assert abs(corr(XS, YS) - 0.594) < 5e-4 and abs(corr(MX, MY) - 0.959) < 5e-4
SY = 0.15
TINTS = ["ink", "accent", "muted", "ink"]


def panel(c):
    c.axes(0, 12, 0, SY * 50, xlabel="", ylabel="", xticks=[0, 3, 6, 9, 12],
           yticks=[SY * (v - 30) for v in (30, 50, 70)], yticklabels=["30", "50", "70"], origin=(0, 0), zero="",
           over=0.4)


@figure("s22-crr-ecological", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt="Two scatter plots of reading hours against vocabulary score. (a) 32 pupils from four schools form a wide rising cloud, r = 0.59. (b) The four school means lie close to a rising line, r = 0.96.")
def ecological(a, b):
    panel(a)
    for k in range(4):
        for x, y in PUPILS[8 * k:8 * k + 8]:
            a.point((x, SY * (y - 30)), color=TINTS[k], hollow=k == 3, r=1.6)
    a.caption = "pupils, $r = 0.59$"
    panel(b)
    for k in range(4):
        b.point((MX[k], SY * (MY[k] - 30)), color=TINTS[k], hollow=k == 3, r=2.4)
    b.caption = "school means, $r = 0.96$"
