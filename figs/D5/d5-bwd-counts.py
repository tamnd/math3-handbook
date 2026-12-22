"""D5, Chapter 8, fig:bwd-counts. Field operations of the decoders for one word of RS_q[q - 1, q - 1 - 2t], t = q/16 errors.

The numbers are the output of TestCounts in examples/D5/rsdecode: multiplications and inversions in F_q.
"""

from math import log10

from mhb.figlib import FULL, figure

NS = [15, 31, 63, 127, 255]
WELCH = [1955, 13343, 97204, 738600, 5750613]
WHOLE = {"P": [120, 410, 1523, 5879, 23695], "S": [123, 419, 1527, 5807, 22623], "B": [124, 415, 1522, 5776, 22504]}
LOCATOR = {"P": [3, 8, 50, 260, 1768], "S": [9, 26, 84, 296, 1104], "B": [7, 13, 49, 157, 577]}
for col in zip(*WHOLE.values()):
    assert max(col) < 1.06 * min(col)

ALT = ("Two axes with logarithmic scales, n from 15 to 255 and the operations from 1 to 10 million. The upper line, "
       "Berlekamp-Welch, rises from 1955 to 5750613. The middle line, with syndromes, rises from 123 to 22623. Below, the "
       "locator needs 3 to 1768 operations by matrices, 9 to 1104 by Euclid and 7 to 577 by the shift register.")


@figure("d5-bwd-counts", size=(FULL * 0.9, 3.3), aspect="auto", alt=ALT)
def draw(c):
    xs = [2 * log10(n / 15) for n in NS]
    end = xs[-1]
    for k in range(8):
        c.segment((-0.08, k), (end + 0.05, k), color="light", width=0.5)
        c.label((-0.12, k), "1" if k == 0 else "10" if k == 1 else f"10^{k}", pos="left", size="scriptsize",
                color="muted")
    for x, n in zip(xs, NS):
        c.label((x, -0.15), str(n), pos="below", size="scriptsize", color="muted")
    c.label((end / 2, -0.75), "n", pos="center", size="footnotesize", gap=0)

    def line(v, color, dash="solid", hollow=False):
        pts = [(x, log10(y)) for x, y in zip(xs, v)]
        c.path(pts, color=color, width=1.0, dash=dash)
        for p in pts:
            c.point(p, color=color, r=2.0, hollow=hollow)

    line(WELCH, "ink")
    line(WHOLE["S"], "accent")
    line(LOCATOR["P"], "muted", hollow=True)
    line(LOCATOR["S"], "accent", dash="dashed")
    line(LOCATOR["B"], "ink", dash="dashed", hollow=True)
    for y, words, color in ((6.76, "Berlekamp-Welch", "ink"), (4.35, "with syndromes", "accent"),
                            (3.42, "locator: matrix", "muted"), (2.98, "locator: Euclid", "accent"),
                            (2.54, "locator: register", "ink")):
        c.text((end + 0.08, y), words, pos="right", size="scriptsize", color=color)
