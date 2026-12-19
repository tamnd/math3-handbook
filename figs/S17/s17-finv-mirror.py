"""S17, Chapter 6, fig:finv-mirror (03-finv-mirror.md).

f(x) = 2x + 3 (solid) and f^{-1}(x) = (x - 3)/2 (dashed), with y = x dotted.
Mirror pairs (1, 5) and (5, 1), (-1, 1) and (1, -1); the graphs meet at (-3, -3).
"""
from mhb.figlib import figure


def halo_ticks(c, n0=0):
    """Put a white halo under the labels that axes() added after item n0, so a curve does not run through them."""
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True

f = lambda x: 2 * x + 3
g = lambda x: (x - 3) / 2
assert f(1) == 5 and g(5) == 1 and f(-1) == 1 and g(1) == -1
assert f(-3) == -3 and g(-3) == -3


@figure("s17-finv-mirror", size=(3.6, 3.6), aspect="equal", alt="A steep solid line y = 2x + 3 and a flat dashed line y = (x - 3)/2 cross at (-3, -3) on the dotted line y = x. The point (1, 5) on the solid line and the point (5, 1) on the dashed line are joined by a dotted segment that the line y = x cuts in half at a right angle.")
def mirror(a):
    _n = len(a.items)
    a.axes(-5.5, 6.5, -5.5, 6.5, xticks=[-4, -2, 2, 4, 6], yticks=[-4, -2, 2, 4, 6])
    halo_ticks(a, _n)
    a.segment((-5.3, -5.3), (6.3, 6.3), color="muted", dash="dotted")
    a.function(f, -4.2, 1.6, color="ink")
    a.function(g, -5.3, 6.3, color="accent", dash="dashed")
    a.segment((1, 5), (5, 1), color="muted", dash="dotted")
    a.point((1, 5), "(1, 5)", pos="right", size="footnotesize")
    a.point((5, 1), "(5, 1)", pos="below", color="accent", size="footnotesize")
    a.point((-3, -3), "(-3, -3)", pos="below right", size="footnotesize")
    a.label((6.3, 6.3), "y = x", pos="below right", color="muted", size="footnotesize")
