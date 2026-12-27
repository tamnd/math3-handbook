"""D14, Chapter 11, fig:pcpg-rounds. Gap, size and alphabet over ten rounds that start with the gap 10^-6."""

import math

from mhb.figlib import FULL, figure

ROUNDS = 10
GAP = [2 ** i * 1e-6 for i in range(ROUNDS + 1)]
assert GAP[-1] > 1e-3 > GAP[-2]
UNIT = 10 / math.log10(GAP[-1] / GAP[0])  # height of one factor 10
LOG_GAP = [UNIT * math.log10(g / GAP[0]) for g in GAP]
SIZE = list(range(ROUNDS + 1))            # log_K of |E_i| / |E_0|
LOW, HIGH = 1.2, 8.5                      # heights of the alphabet, not to scale

ALT = ("Three panels with the rounds 0 to 10 on the horizontal axis. Left panel, title gap: eleven points on a rising straight line on a logarithmic scale, from one millionth in round 0 to a little more than one thousandth in round 10. "
       "Middle panel, title size: eleven points on a rising straight line on a logarithmic scale. The marks are 1, K to the 5 and K to the 10, so each round multiplies the size by K, the largest factor that the theorem allows. "
       "Right panel, title alphabet: a line that is low at each whole number and jumps up and down again inside each round. The low level has the mark 1024. The high level has no number, and the height is not to scale.")


@figure("d14-pcpg-rounds", size=(FULL, 1.75), panels=3, aspect="auto", share=False, alt=ALT)
def draw(a, b, d):
    style = dict(xlabel="i", ylabel="", xticks=[0, 5, 10], over=0.7, zero="")
    a.axes(0, 10, 0, 10, yticks=[0, UNIT, 2 * UNIT, 3 * UNIT], yticklabels=["$10^{-6}$", "$10^{-5}$", "$10^{-4}$", "$10^{-3}$"], **style)
    b.axes(0, 10, 0, 10, yticks=[0, 5, 10], yticklabels=["$1$", "$K^5$", "$K^{10}$"], **style)
    d.axes(0, 10, 0, 10, yticks=[LOW], yticklabels=["$1024$"], **style)
    for c, heights in ((a, LOG_GAP), (b, SIZE)):
        c.polyline(list(enumerate(heights)), color="accent", width=1.2)
        c.points(list(enumerate(heights)), color="accent", r=1.9)
    line = [(0, LOW)]
    for i in range(ROUNDS):
        line += [(i + 0.35, LOW), (i + 0.35, HIGH), (i + 0.7, HIGH), (i + 0.7, LOW), (i + 1, LOW)]
    assert all((i, LOW) in line for i in range(ROUNDS + 1))
    d.polyline(line, color="accent", width=1.2)
    for c, title in ((a, "gap"), (b, "size"), (d, "alphabet")):
        c.text((5, 11.6), title, size="small")
