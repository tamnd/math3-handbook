"""S18, Chapter 7, fig:logd-slope (03-logd-common-natural.md).

y = 2^x with the chords from (0, 1) to (h, 2^h) for h = 1, 1/2, 1/4 (slopes 1, 0.83, 0.76), and the dashed line
through (0, 1) with slope ln 2 ~ 0.693.
"""
import math

from mhb.figlib import FULL, figure

HS = [1, 0.5, 0.25]
slope = {h: (2 ** h - 1) / h for h in HS}
assert [round(slope[h], 2) for h in HS] == [1.0, 0.83, 0.76]
L2 = math.log(2)
assert abs(L2 - 0.693) < 5e-4 and all(slope[h] > L2 for h in HS)
TIPS = {0.5: (0.75, 1.15), 0.25: (0.5, 0.95)}
assert all(t[1] < 1 + L2 * t[0] for t in TIPS.values())


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-logd-slope", size=(FULL * 0.85, 2.0), aspect="auto", alt="The curve y = 2 to the x from x = -0.6 to 1.25. Three straight chords start at (0, 1) and end on the curve at x = 1, 0.5 and 0.25, with slopes 1, 0.83 and 0.76. A dashed line through (0, 1) with slope ln 2, about 0.693, touches the curve there; the shorter chords lie closer to it.")
def fig(c):
    halo_axes(c, -0.6, 1.3, 0, 2.6, xticks=[-0.5, 0.25, 0.5, 1], xticklabels=["-0.5", r"\tfrac14", r"\tfrac12", "1"],
                 yticks=[1, 2])
    c.function(lambda x: 2 ** x, -0.6, 1.25, color="ink")
    c.function(lambda x: 1 + L2 * x, -0.6, 1.3, color="muted", dash="dashed")
    c.label((1.3, 1 + 1.3 * L2), r"\text{slope } \ln 2", pos="below right", color="muted", size="footnotesize")
    c.label((1.22, 2 ** 1.22), r"y = 2^x", pos="left", size="footnotesize")
    for i, h in enumerate(HS):
        col = f"series{i + 1}"
        c.segment((0, 1), (h, 2 ** h), color=col, width=1.0)
        c.point((h, 2 ** h), color=col)
        if i == 0:
            c.label((h, 2 ** h), "1", pos="below right", color=col, size="scriptsize")
        else:
            mid = (h / 2, (1 + 2 ** h) / 2)
            tip = TIPS[h]
            c.segment(mid, tip, color=col, width=0.4)
            c.label(tip, f"{slope[h]:.2f}", pos="right", color=col, size="scriptsize")
    c.point((0, 1))
