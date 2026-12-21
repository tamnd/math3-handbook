"""S17, Chapter 6, fig:finv-self (05-finv-rules.md).

(a) y = 1/x for 1/4 <= |x| <= 4. (b) y = (x + 1)/(x - 1) on [-4, 0.6] and [1.5, 5], with the dotted asymptotes x = 1 and y = 1.
The drawn pieces are symmetric about y = x (dotted).
"""
from mhb.figlib import FULL, figure


def halo_ticks(c, n0=0):
    """Put a white halo under the labels that axes() added after item n0, so a curve does not run through them."""
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True

r = lambda x: 1 / x
h = lambda x: (x + 1) / (x - 1)
for x in (-3, 0.5, 2, 3, 5):
    assert abs(h(h(x)) - x) < 1e-12
assert abs(h(-4) - 0.6) < 1e-12 and abs(h(0.6) + 4) < 1e-12
assert abs(h(1.5) - 5) < 1e-12 and abs(h(5) - 1.5) < 1e-12


@figure("s17-finv-self", size=(FULL, 2.9), panels=2, share=False, aspect="equal", alt="Left: the two branches of the hyperbola y = 1/x, one in the first quarter and one in the third, symmetric about the dotted line y = x. Right: the two branches of y = (x + 1)/(x - 1) around the dotted lines x = 1 and y = 1, also symmetric about the dotted line y = x.")
def self_inverse(a, b):
    # the branch of 1/x for x < 0 lies below the x-axis and left of the y-axis: the negative tick labels go on
    # the other side of each axis
    a.axes(-4.4, 4.4, -4.4, 4.4, xticks=[-4, -2, 2, 4], yticks=[-4, -2, 2, 4], xticklabels=["", "", "2", "4"],
           yticklabels=["", "", "2", "4"], zero="", halo=True)
    for t in (-4, -2):
        a.label((t, 0), f"{t}", pos="above", size="footnotesize", gap=2.6)
        a.label((0, t), f"{t}", pos="right", size="footnotesize", gap=2.6)
    a.segment((-4.2, -4.2), (4.2, 4.2), color="muted", dash="dotted")
    a.function(r, 0.25, 4, n=400, color="ink")
    a.function(r, -4, -0.25, n=400, color="ink")
    a.point((1, 1), "(1, 1)", pos="above right", size="footnotesize")
    a.point((-1, -1), "(-1, -1)", pos="below left", size="footnotesize")
    a.caption = "the function $1/x$"
    _n = len(b.items)
    b.axes(-4.4, 5.4, -4.4, 5.4, xticks=[-4, -2, 1, 2, 4], yticks=[-4, -2, 1, 2, 4], halo=True)
    halo_ticks(b, _n)
    b.segment((-4.2, -4.2), (5.2, 5.2), color="muted", dash="dotted")
    b.segment((1, -4.2), (1, 5.2), color="muted", dash="dotted")
    b.segment((-4.2, 1), (5.2, 1), color="muted", dash="dotted")
    b.function(h, -4, 0.6, n=400, color="ink")
    b.function(h, 1.5, 5, n=400, color="ink")
    b.point((1 + 2 ** 0.5, 1 + 2 ** 0.5), color="accent")
    b.point((1 - 2 ** 0.5, 1 - 2 ** 0.5), color="accent")
    b.caption = "the function $(x + 1)/(x - 1)$"
