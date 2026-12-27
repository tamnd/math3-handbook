"""A15, Chapter 5, fig:fusn-chain. A chain of three steps in Alperin's fusion theorem."""

from mhb.figlib import WIDE, figure, tint

ALT = ("A large frame with the name P. In it four small circles A0, A1, A2, A3 from left to right, alternately lower and higher. Three overlapping ellipses Q1, Q2, "
       "Q3: the first contains A0 and A1, the second A1 and A2, the third A2 and A3. Arrows g1, g2, g3 lead from each circle to the next. A dashed arrow g runs below "
       "from A0 to A3.")


@figure("a15-fusn-chain", size=(WIDE, 2.7), alt=ALT)
def chain(c):
    import math
    pts = [(0, 0), (2.6, 0.9), (5.2, 0), (7.8, 0.9)]
    c.rounded_rect(-1.25, -1.75, 9.05, 2.4, 0.3, color="muted", width=0.8)
    c.label((9.05, 2.4), "P", pos="above left")
    for i in range(3):
        (a, b), (u, v) = pts[i], pts[i + 1]
        mx, my, t = (a + u) / 2, (b + v) / 2, math.atan2(v - b, u - a)
        ell = [(mx + 2.0 * math.cos(s) * math.cos(t) - 0.82 * math.sin(s) * math.sin(t),
                my + 2.0 * math.cos(s) * math.sin(t) + 0.82 * math.sin(s) * math.cos(t)) for s in [2 * math.pi * k / 96 for k in range(96)]]
        for p in (pts[i], pts[i + 1]):
            d = ((p[0] - mx) * math.cos(t) + (p[1] - my) * math.sin(t)) / 2.0
            assert abs(d) + 0.36 / 2.0 < 1
        c.path(ell, closed=True, color="series%d" % (i + 2), width=1.1)
        c.label((mx, my + 0.95), f"Q_{i + 1}", pos="above", color="series%d" % (i + 2), size="small")
    for i, p in enumerate(pts):
        c.circle(p, 0.36, fill=tint("series1", 0.75), color="ink", width=0.8)
        c.label(p, f"A_{i}", pos="center", size="small")
    for i in range(3):
        (a, b), (u, v) = pts[i], pts[i + 1]
        L = math.hypot(u - a, v - b)
        dx, dy = (u - a) / L, (v - b) / L
        c.arrow((a + 0.45 * dx, b + 0.45 * dy), (u - 0.45 * dx, v - 0.45 * dy), width=1.1)
        c.label(((a + u) / 2, (b + v) / 2 - 0.05), f"g_{i + 1}", pos="below", size="small")
    c.path([(0.15, -0.42), (1.2, -1.1), (3.6, -1.35), (6.2, -0.95), (7.65, 0.46)], smooth=True, arrow="->", dash="dashed", color="ink", width=1.1)
    c.label((3.6, -1.32), "g", pos="above", size="small")
