"""S18, Chapter 4, fig:expf-data (04-expf-two-points.md).

(a) A = 100, 135, 170, 205, 240 on the line 100 + 35t, with equal steps. (b) B = 100, 135, 182, 246, 332 near the
curve 100 * 1.35^t, with steps 35, 47, 64, 86. (c) Both models for 0 <= t <= 10: 450 against about 2011.
"""
from mhb.figlib import FULL, figure

A = [100, 135, 170, 205, 240]
B = [100, 135, 182, 246, 332]
assert all(A[t] == 100 + 35 * t for t in range(5))
assert all(abs(B[t] - 100 * 1.35 ** t) < 0.6 for t in range(5))
STEPS = [B[t + 1] - B[t] for t in range(4)]
assert STEPS == [35, 47, 64, 86]
assert round(100 * 1.35 ** 10) == 2011 and 100 + 35 * 10 == 450


def stairs(p, vals, color):
    for t in range(4):
        p.segment((t, vals[t]), (t + 1, vals[t]), color="muted", dash="dotted")
        p.segment((t + 1, vals[t]), (t + 1, vals[t + 1]), color=color, width=1.6)
        p.label((t + 1, (vals[t] + vals[t + 1]) / 2), str(vals[t + 1] - vals[t]), pos="right", size="scriptsize",
                color=color)


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-expf-data", size=(FULL, 2.1), panels=3, share=False, aspect="auto", alt="Three graphs. First: the five data of A on a straight line, with equal steps up of 35. Second: the five data of B on a rising curve, with steps up of 35, 47, 64 and 86. Third: the line and the curve from t = 0 to t = 10; the line ends at 450 and the curve at about 2011.")
def data(a, b, c):
    for p in (a, b):
        halo_axes(p, -0.2, 4.6, 0, 360, xlabel="t", xticks=[1, 2, 3, 4], yticks=[100, 200, 300])
    a.function(lambda t: 100 + 35 * t, 0, 4.3, n=2, color="ink")
    stairs(a, A, "ink")
    for t in range(5):
        a.point((t, A[t]), color="ink")
    a.caption = "$A$: equal steps"
    b.function(lambda t: 100 * 1.35 ** t, 0, 4.25, n=201, color="accent")
    stairs(b, B, "accent")
    for t in range(5):
        b.point((t, B[t]), color="accent")
    b.caption = "$B$: growing steps"
    halo_axes(c, -0.4, 10.6, 0, 2150, xlabel="t", ylabel="", xticks=[2, 4, 6, 8, 10], yticks=[500, 1000, 1500, 2000])
    c.function(lambda t: 100 + 35 * t, 0, 10, n=2, color="ink")
    c.function(lambda t: 100 * 1.35 ** t, 0, 10, n=301, color="accent")
    c.point((10, 450), color="ink", label="450", pos="above")
    c.point((10, 100 * 1.35 ** 10), color="accent", label=r"\approx 2011", pos="left")
    c.caption = "up to $t = 10$"
