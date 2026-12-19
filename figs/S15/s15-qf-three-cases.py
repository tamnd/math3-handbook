"""S15, Chapter 8, fig:qf-three-cases (02-qf-discriminant.md).

Three panels with the graphs of y = x^2 - 4x + c for c = 3, 4, 5: two crossings (1 and 3), one touching point (2),
and no common point with the x-axis. The panel caption gives the discriminant.
"""
from mhb.figlib import FULL, figure

CASES = [(3, 4, [1, 3]), (4, 0, [2]), (5, -4, [])]
assert all(16 - 4 * c == d for c, d, _ in CASES)
assert all(r * r - 4 * r + c == 0 for c, _, rs in CASES for r in rs)


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-qf-three-cases", size=(FULL, 1.9), panels=3, share=True, aspect="auto", alt="Three cup-shaped graphs side by side with the same shape, at three heights. The first crosses the x-axis at 1 and 3. The second touches the x-axis at 2. The third lies above the x-axis, with its lowest point at height 1.")
def three(a, b, d):
    for panel, (c, disc, roots) in zip((a, b, d), CASES):
        # The curve runs through the tick labels at the roots and the label 4 on the y-axis, so these labels sit
        # beside their ticks, off the curve.
        halo_axes(panel, -0.6, 4.6, -1.6, 5.6, xticks=[1, 2, 3, 4], yticks=[2, 4], grid=True,
                  xticklabels=["" if r in roots else str(r) for r in (1, 2, 3, 4)], yticklabels=["2", ""])
        for r in roots:
            panel.label((r, 0), str(r), pos={1: "below left", 2: "below", 3: "below right"}[r], size="footnotesize",
                        gap=2.6)
        panel.label((0, 4), "4", pos={3: "right", 4: "below left", 5: "left"}[c], size="footnotesize", gap=2.6)
        f = lambda x, c=c: x * x - 4 * x + c
        panel.function(f, 2 - (5.4 - (c - 4)) ** 0.5, 2 + (5.4 - (c - 4)) ** 0.5, color="ink")
        for r in roots:
            panel.point((r, 0), color="accent")
        panel.caption = rf"$y = x^2 - 4x + {c}$, $D = {disc}$"
