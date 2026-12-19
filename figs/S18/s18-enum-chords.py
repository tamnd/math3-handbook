"""S18, Chapter 6, fig:enum-chords (04-enum-natural-exp.md).

y = e^x with the chords from (0, 1) to (h, e^h) for h = 1, 1/2, 1/4, and the dashed tangent y = 1 + x.
"""
import math

from mhb.figlib import FULL, figure

HS = [1, 0.5, 0.25]
slope = {h: (math.exp(h) - 1) / h for h in HS}
assert [round(slope[h], 2) for h in HS] == [1.72, 1.30, 1.14]
TIPS = {0.5: (0.62, 1.2), 0.25: (0.42, 0.75)}  # the slope labels sit below the tangent, joined by thin lines
assert all(t[1] < 1 + t[0] for t in TIPS.values())


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-enum-chords", size=(FULL * 0.8, 2.5), aspect="auto", alt="The curve y = e to the x from x = -0.5 to 1.15. Three straight chords start at (0, 1) and end on the curve at x = 1, 0.5 and 0.25, with slopes 1.72, 1.30 and 1.14. A dashed line y = 1 + x touches the curve at (0, 1); the shorter chords lie closer to it.")
def fig(c):
    halo_axes(c, -0.5, 1.2, 0, 3.1, xlabel=r"x", ylabel=r"y", xticks=[-0.5, 0.25, 0.5, 1], xticklabels=["-0.5", r"\tfrac14", r"\tfrac12", "1"],
                 yticks=[1, 2, 3])
    c.function(math.exp, -0.5, 1.13, color="ink")
    c.function(lambda x: 1 + x, -0.5, 1.15, color="muted", dash="dashed")
    c.label((1.15, 2.15), r"y = 1 + x", pos="below right", color="muted", size="footnotesize")
    c.label((1.13, math.exp(1.13)), r"y = e^x", pos="left", size="footnotesize")
    for i, h in enumerate(HS):
        col = f"series{i + 1}"
        c.segment((0, 1), (h, math.exp(h)), color=col, width=1.0)
        c.point((h, math.exp(h)), color=col)
        if i == 0:
            c.label((h, math.exp(h)), f"{slope[h]:.2f}", pos="right", color=col, size="scriptsize")
        else:
            mid = (h / 2, (1 + math.exp(h)) / 2)
            tip = TIPS[h]
            c.segment(mid, tip, color=col, width=0.4)
            c.label(tip, f"{slope[h]:.2f}", pos="right", color=col, size="scriptsize")
    c.point((0, 1))
