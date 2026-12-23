"""F9, Chapter 1, fig:absm-ctm. Reflection, a countable submodel, and the collapse.

The heights stand for ranks. The submodel N has the levels LEVELS of V_beta. The collapse sends the k-th level of N
to the height k * STEP, so it closes the gaps and keeps the order.
"""

from mhb.figlib import FULL, figure, tint

TOP = 3.0                                        # the height of V_beta
LEVELS = [0.25, 0.5, 0.75, 1.0, 1.75, 2.0, 2.65]    # the first four have no gap below them
STEP = 0.25
IMAGE = [STEP * (k + 1) for k in range(len(LEVELS))]
assert all(m <= n for m, n in zip(IMAGE, LEVELS)) and IMAGE[:4] == LEVELS[:4]
ALPHA = IMAGE[-1] + STEP
SLOPE = 0.45
SHIFT = [-0.5, 0.3, -0.1, 0.55, 0.45, -0.4, 0.35]   # where a point sits in its level, as a part of the half width
MARKED = [3, 4, 6]
assert ALPHA < TOP

ALT = ("Three cones with the tip at the bottom. The first is filled and labelled V_beta, with its height beta. The "
       "second has the same outline, dashed, and seven points of the countable submodel N at uneven heights. The third "
       "is filled, narrower and lower, labelled M, with height alpha, and has seven points at even heights. Dashed "
       "arrows go from three points of N to points of M: the lowest one stays at its height, the others go down.")


@figure("f9-absm-ctm", size=(FULL * 0.95, 2.4), alt=ALT)
def ctm(c):
    x1, x2, x3 = 0.0, 4.0, 8.0

    def cone(x, top, **kw):
        c.polygon([(x, 0), (x + SLOPE * top, top), (x - SLOPE * top, top)], width=0.8, **kw)

    cone(x1, TOP, color="ink", fill=tint("ink", 0.9))
    cone(x2, TOP, color="muted", dash="dashed")
    cone(x3, ALPHA, color="accent", fill=tint("accent", 0.88))
    c.label((x1, 2.1), r"V_\beta", pos="center", size="footnotesize")
    c.label((x1 - SLOPE * TOP, TOP), r"\beta", pos="left", size="footnotesize")
    c.label((x2, TOP), r"N \preccurlyeq V_\beta", pos="above", size="footnotesize", gap=4)
    c.label((x3, ALPHA), r"M", pos="above", size="footnotesize", color="accent", gap=4)
    c.label((x3 + SLOPE * ALPHA, ALPHA), r"\alpha", pos="right", size="footnotesize", color="accent")
    pts = [(x2 + s * SLOPE * y, y) for s, y in zip(SHIFT, LEVELS)]
    img = [(x3 + s * SLOPE * y, y) for s, y in zip(SHIFT, IMAGE)]
    for k in range(len(LEVELS)):
        c.point(pts[k], r=1.9, color="ink")
        c.point(img[k], r=1.9, color="accent")
    for k in MARKED:
        (a, b), (p, q) = pts[k], img[k]
        c.arrow((a + 0.12, b - 0.12 * (b - q) / (p - a)), (p - 0.12, q + 0.12 * (b - q) / (p - a)), color="muted", width=0.6,
                dash="dashed")
    c.label((6.0, 2.35), r"\pi", pos="above", size="footnotesize", color="muted")
    for x, w in ((x1, "reflection"), (x2, "countable submodel"), (x3, "collapse")):
        c.text((x, -0.35), w, size="scriptsize")
