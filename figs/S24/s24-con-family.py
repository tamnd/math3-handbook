"""S24, Chapter 4, fig:con-family (04-con-parabola.md).

Ellipses with the vertex (0, 0) and the focus (1, 0): (x - a)^2/a^2 + y^2/(2a - 1) = 1 for a = 1.5, 3 and 6. As a
grows, the far end runs away and the near end tends to the parabola y^2 = 4x, which has the same vertex and focus.
"""
import math

from mhb.figlib import WIDE, figure

for a in (1.5, 3, 6):
    b2 = 2 * a - 1
    assert abs(a - math.sqrt(a * a - b2) - 1) < 1e-12  # focus at a - c = 1

ALT = ("Axes with x from 0 to 7 and y from -5 to 5. Three ellipses, each with its left end at the origin and a focus "
       "at (1, 0), growing longer to the right for a = 1.5, 3 and 6. The parabola y squared = 4x, thick, opens to the "
       "right from the origin, and the larger ellipses hug it near the origin.")


@figure("s24-con-family", size=(WIDE, 2.8), aspect="equal", alt=ALT)
def family(cv):
    XM, YM = 7.0, 4.6
    cv.axes(-0.5, XM, -YM, YM, xticks=[3, 6], xticklabels=["", ""], yticks=[])
    for x in (3, 6):   # an ellipse ends at each tick, so the number goes to its right
        cv.label((x, 0), str(x), pos="below right", size="footnotesize", gap=2.6)
    for a, col in ((1.5, "muted"), (3, "muted"), (6, "ink")):
        b = math.sqrt(2 * a - 1)
        pts = [(a - a * math.cos(t / 200 * 2 * math.pi), b * math.sin(t / 200 * 2 * math.pi)) for t in range(201)]
        segs, cur = [], []
        for p in pts:
            if p[0] <= XM:
                cur.append(p)
            elif cur:
                segs.append(cur)
                cur = []
        if cur:
            segs.append(cur)
        if len(segs) == 2 and segs[0][0] == pts[0]:
            segs = [segs[1] + segs[0]]
        for s in segs:
            cv.curve(s, color=col)
    ys = [-YM + 2 * YM * i / 120 for i in range(121)]
    cv.curve([(y * y / 4, y) for y in ys if y * y / 4 <= XM], width=1.8)
    cv.point((1, 0), "F", pos="above right", color="accent")
    cv.label((XM * 0.62, math.sqrt(4 * XM * 0.62)), "y^2 = 4x", pos="above left", size="footnotesize")
