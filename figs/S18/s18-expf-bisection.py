"""S18, Chapter 4, fig:expf-bisection (02-expf-properties.md).

(a) y = 2^x and the line y = 5, meeting above log2 5 ~ 2.3219 in [2, 3]. (b) The nested intervals of the halving
for 2^x = 5, from [2, 3] down to [2.3125, 2.375].
"""
import math

from mhb.figlib import FULL, figure

X = math.log2(5)
assert abs(X - 2.3219) < 1e-4


def halve(a, b, steps):
    out = [(a, b)]
    for _ in range(steps):
        m = (a + b) / 2
        if 2 ** m <= 5:
            a = m
        else:
            b = m
        out.append((a, b))
    return out


IV = halve(2.0, 3.0, 4)
assert IV == [(2, 3), (2, 2.5), (2.25, 2.5), (2.25, 2.375), (2.3125, 2.375)]
assert all(a <= X <= b for a, b in IV)


def show(v):
    return f"{v:g}"


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-expf-bisection", size=(FULL, 2.2), panels=2, share=False, ratios=(1.0, 1.25), aspect="auto", alt="Left: the curve y = 2 to the x for x from 0 to 3.2 and the horizontal line y = 5, which meet above a point between 2 and 3; the interval from 2 to 3 is marked on the x-axis. Right: a number line from 2 to 3 with five bars under it, each half as long as the one before and each inside the one before: from 2 to 3, from 2 to 2.5, from 2.25 to 2.5, from 2.25 to 2.375 and from 2.3125 to 2.375. A dotted vertical line at about 2.32 passes through all of them.")
def bisection(a, b):
    halo_axes(a, -0.3, 3.3, 0, 9.4, xticks=[1, 2, 3], yticks=[1, 4, 5, 8])
    a.function(lambda x: 2 ** x, -0.3, 3.15, n=301, color="accent")
    a.segment((-0.3, 5), (3.3, 5), color="muted")
    a.segment((X, 0), (X, 5), color="muted", dash="dotted")
    a.point((X, 5), color="ink")
    a.segment((2, 0), (3, 0), color="ink", width=2.4)
    a.label((0.6, 5), "y = 5", pos="above", color="muted")
    a.label((1.0, 2), "y = 2^x", pos="above left", color="accent")
    a.caption = "the curve and the line"
    b.number_line(2, 3, step=0.125, every=4, arrows="->")
    for i, (u, v) in enumerate(IV):
        y = -0.8 * (i + 1)
        b.segment((u, y), (v, y), color="accent", width=2.4)
        b.label((3.05, y), rf"[{show(u)},\ {show(v)}]", pos="right", size="footnotesize")
    b.segment((X, 0.15), (X, -0.8 * len(IV) - 0.3), color="muted", dash="dotted")
    b.caption = "four halvings"
