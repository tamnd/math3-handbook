"""S22, Chapter 7, fig:lsl-opening (index.md).

The 12 invented days of S22 Chapter 6 with the least-squares line y = -67.2 + 7.25x. A vertical segment joins each
point to the line; its signed length is the residual.
"""
from mhb.figlib import FULL, figure

from s22_crr_draw import DRINKS, TEMPS, lsq, scatter

SY = 0.1
B, A = lsq(TEMPS, DRINKS)
assert abs(B - 7.2455) < 1e-4 and abs(A + 67.164) < 1e-3
RES = [d - (A + B * t) for t, d in zip(TEMPS, DRINKS)]
assert abs(sum(RES)) < 1e-9 and abs(max(RES) - 9.8) < 0.05 and abs(min(RES) + 10.0) < 0.05


@figure("s22-lsl-opening", size=(FULL * 0.6, 2.2), aspect="auto", alt="The 12 points of temperature against cold drinks sold, with a rising straight line through them. A short vertical segment joins each point to the line; some points lie above the line and some below.")
def opening(c):
    c.axes(20, 36, 0, 12, xlabel="^\\circ C", ylabel="", xticks=[20, 24, 28, 32, 36],
           yticks=[SY * (v - 80) for v in (80, 120, 160, 200)], yticklabels=["80", "120", "160", "200"],
           origin=(20, 0), zero="")
    c.function(lambda t: SY * (A + B * t - 80), 21, 36, color="accent")
    for t, d in zip(TEMPS, DRINKS):
        c.segment((t, SY * (d - 80)), (t, SY * (A + B * t - 80)), color="muted", width=0.6)
    scatter(c, TEMPS, DRINKS, sy=SY, y0=80)
    c.text((20, 12.6), "drinks", pos="right", size="footnotesize")
