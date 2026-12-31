"""G27, Chapter 5, fig:indd-compare. The three dimensions and the results that join them.

Three boxes hold ind, Ind and dim. An arrow from Ind to ind carries "ind is at most Ind" (for normal spaces), a
double arrow between Ind and dim carries "dimension zero" (Ind <= 0 exactly when dim <= 0, for normal spaces),
and a frame around all three carries "coincidence theorem" (all three equal for separable metric spaces). The
program checks that the boxes do not overlap and that the frame contains them.
"""

from mhb.figlib import FULL, figure

BW, BH = 1.3, 0.6
XS = {"ind": 0.0, "Ind": 4.0, "dim": 8.0}
Y = 1.2
BOX = {k: (x - BW / 2, Y - BH / 2, x + BW / 2, Y + BH / 2) for k, x in XS.items()}
FRAME = (-1.1, 0.0, 9.1, 2.35)
vals = sorted(BOX.values())
assert all(a[2] < b[0] for a, b in zip(vals, vals[1:]))
assert all(FRAME[0] < b[0] and b[2] < FRAME[2] and FRAME[1] < b[1] and b[3] < FRAME[3] for b in vals)

ALT = ("Three boxes in a row hold ind, Ind and dim. An arrow from Ind to ind is labelled: ind is at most Ind, for "
       "normal spaces. A double arrow between Ind and dim is labelled: Ind is at most 0 exactly when dim is at "
       "most 0, for normal spaces. A frame around all three is labelled: for separable metric spaces all three "
       "are equal, the coincidence theorem.")

NAMES = {"ind": r"\operatorname{ind}", "Ind": r"\operatorname{Ind}", "dim": r"\dim"}


@figure("g27-indd-compare", size=(FULL * 0.9, 1.7), panels=1, alt=ALT)
def plot(c):
    c.rounded_rect(*FRAME, 0.2, color="muted", width=0.6, dash="dashed")
    for k, (x0, y0, x1, y1) in BOX.items():
        c.rounded_rect(x0, y0, x1, y1, 0.12, color="ink", width=0.8)
        c.label((XS[k], Y), NAMES[k], pos="center")
    c.arrow((XS["Ind"] - BW / 2 - 0.1, Y), (XS["ind"] + BW / 2 + 0.1, Y), color="accent")
    c.label(((XS["ind"] + XS["Ind"]) / 2, Y + 0.05), r"\operatorname{ind} \le \operatorname{Ind}", pos="above",
            size="footnotesize", color="accent")
    c.label(((XS["ind"] + XS["Ind"]) / 2, Y - 0.05), r"\text{normal spaces}", pos="below", size="footnotesize")
    c.arrow((XS["Ind"] + BW / 2 + 0.1, Y), (XS["dim"] - BW / 2 - 0.1, Y), color="accent", both=True)
    c.label(((XS["Ind"] + XS["dim"]) / 2, Y + 0.05), r"\operatorname{Ind} \le 0 \iff \dim \le 0",
            pos="above", size="footnotesize", color="accent")
    c.label(((XS["Ind"] + XS["dim"]) / 2, Y - 0.05), r"\text{normal spaces}", pos="below", size="footnotesize")
    c.label((4.0, FRAME[1] + 0.05), r"\text{separable metric spaces: all three are equal (coincidence theorem)}",
            pos="above", size="footnotesize")
    c.view(FRAME[0] - 0.1, FRAME[2] + 0.1, FRAME[1] - 0.1, FRAME[3] + 0.1)
