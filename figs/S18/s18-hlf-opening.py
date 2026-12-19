"""S18, Chapter 10, fig:hlf-opening (index.md).

The caffeine of one cup, 100 * (1/2)^(t/5) mg, for t = 0 to 21 hours after 8:00. Dots at the halving steps
t = 0, 5, 10, 15, 20 with 100, 50, 25, 12.5, 6.25 mg. A dashed level at 10 mg meets the curve at t = 5 log2 10.
"""
import math

from mhb.figlib import FULL, figure

H = 5
Q = lambda t: 100 * 0.5 ** (t / H)
STEPS = [(5 * k, Q(5 * k)) for k in range(5)]
assert [v for _, v in STEPS] == [100, 50, 25, 12.5, 6.25]
T10 = H * math.log2(10)
assert abs(Q(T10) - 10) < 1e-9 and 16.6 < T10 < 16.7


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-hlf-opening", size=(FULL * 0.9, 2.3), aspect="auto", alt="A curve that falls from 100 mg at 8:00 toward the time axis. Dots at 8:00, 13:00, 18:00, 23:00 and 4:00 have the heights 100, 50, 25, 12.5 and 6.25 mg. A dashed line at 10 mg meets the curve at a point marked with a question mark between 23:00 and 4:00.")
def fig(c):
    halo_axes(c, 0, 21.5, 0, 105, xlabel=r"\text{time}", ylabel=r"\text{mg}", xticks=[0, 5, 10, 15, 20],
                 xticklabels=[r"\text{8:00}", r"\text{13:00}", r"\text{18:00}", r"\text{23:00}", r"\text{4:00}"], yticks=[25, 50, 75, 100], zero="")
    c.function(Q, 0, 21.5, color="series1")
    for t, v in STEPS[1:]:
        c.segment((t, 0), (t, v), color="muted", dash="dashed")
        c.segment((t - 5, v), (t, v), color="muted", dash="dashed")
    labels = ["100", "50", "25", "12.5", "6.25"]
    for (t, v), s in zip(STEPS, labels):
        c.point((t, v), color="series1")
        if t:
            c.label((t, v), s, pos="below right" if t == 20 else "above right", size="footnotesize", math=False,
                    halo=t == 20)  # 6.25 sits on the time axis
    c.segment((0, 10), (21.5, 10), color="series2", dash="dashed")
    c.label((0, 10), "10", pos="left", size="footnotesize", color="series2", math=False)
    c.point((T10, 10), hollow=True, color="series2")
    c.label((T10, 10), "?", pos="above", color="series2", math=False)
