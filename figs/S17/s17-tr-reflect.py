"""S17, Chapter 2, fig:tr-reflect (04-tr-reflect.md).

(a) f and -f(x). (b) f and f(-x). (c) f and -f(-x), the half turn about the origin.
"""
from mhb.figlib import FULL, figure


def halo_ticks(c, n0=0):
    """Put a white halo under the labels that axes() added after item n0, so a curve does not run through them."""
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True

K = [(-3, 1), (-1, 3), (1, 0), (3, 2)]
MX = [(x, -y) for x, y in K]
MY = [(-x, y) for x, y in K]
HT = [(-x, -y) for x, y in K]
assert MY[1] == (1, 3) and HT[1] == (1, -3)


def panel(a, img, cap, lab, at, pos):
    _n = len(a.items)
    a.axes(-3.6, 3.6, -3.5, 3.5, xticks=[-3, -1, 1, 3], yticks=[-3, -1, 1, 3], grid=True)
    halo_ticks(a, _n)
    a.polyline(K, color="ink", width=1.2)
    a.polyline(img, color="accent", width=1.2, dash="dashed")
    a.label(at, lab, pos=pos, size="footnotesize", color="accent")
    a.caption = cap


@figure("s17-tr-reflect", size=(FULL, 2.2), panels=3, share=False, aspect="auto", alt="Three panels, each with the broken line of the chapter and a dashed image: the image in the x-axis, below the axis; the image in the y-axis; and the image under a half turn about the origin.")
def reflect(a, b, c):
    panel(a, MX, "$y = -f(x)$", "-f(x)", (3, -2), "below")
    panel(b, MY, "$y = f(-x)$", "f(-x)", (-3, 2), "above")
    panel(c, HT, "$y = -f(-x)$", "-f(-x)", (1, -3), "below right")
