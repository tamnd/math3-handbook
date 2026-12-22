"""S10, Chapter 1, fig:bz-reference. One valley, two zero levels. A hilltop at 90 m above the sea, a lake surface at
40 m and the bottom of the lake at 15 m. Measured from the lake surface instead, the same places are at 50, 0 and
-25 m. The step from one place to another is the same on both scales."""

from mhb.figlib import FILL, FULL, figure, tint
from s10kit_bz import vline

TOP, LAKE, BOTTOM = 90, 40, 15
U = 0.022


@figure("s10-bz-reference", size=(FULL, 2.6), alt="A profile of a hill next to a lake, with two height scales. On the left scale, from sea level, the hilltop is at 90, the lake surface at 40 and the lake bottom at 15 metres. On the right scale, from the lake surface, they are at 50, 0 and -25.")
def reference(c):
    Y = lambda h: h * U
    # the ground: a hill on the left, the lake on the right
    ground = [(0.6, Y(0)), (0.6, Y(55)), (1.4, Y(80)), (2.0, Y(TOP)), (2.6, Y(78)), (3.4, Y(LAKE)),
              (3.9, Y(BOTTOM)), (5.2, Y(BOTTOM)), (5.6, Y(LAKE)), (6.4, Y(48)), (6.4, Y(0))]
    c.polygon(ground, fill=tint("muted", 0.85), color="ink", width=0.6)
    c.polygon([(3.4, Y(LAKE)), (3.9, Y(BOTTOM)), (5.2, Y(BOTTOM)), (5.6, Y(LAKE))], fill=tint("accent", 0.8),
              color="ink", width=0.6)
    for x, h in ((2.0, TOP), (4.5, LAKE), (4.5, BOTTOM)):
        c.point((x, Y(h)), color="accent", r=2.2)
        c.path([(0.05, Y(h)), (7.0, Y(h))], color="muted", width=0.4, dash="dotted")
    # left scale: from the sea, right scale: from the lake surface
    vline(c, 0, 100, unit=U, x=0.0, step=10, every=1, side="left", labels={v: (str(v) if v in (0, 15, 40, 90) else "") for v in range(0, 101, 10)}, shade=False, over=0.15)
    for h in (15,):
        c.label((-0.12, Y(h)), str(h), pos="left", size="footnotesize", gap=1.5)
    c.text((0.0, Y(100) + 0.25), "from the sea", pos="above", size="footnotesize")
    Yr = lambda v: Y(v + LAKE)
    x = 7.1
    c.path([(x, Yr(-40) - 0.0), (x, Yr(60) + 0.15)], color="ink", width=0.7, arrow="<->")
    c.polygon([(x - 0.09, Yr(-40)), (x + 0.09, Yr(-40)), (x + 0.09, Yr(0)), (x - 0.09, Yr(0))],
              fill=tint("accent", 0.9), color=tint("accent", 0.9), width=0.1, layer=FILL)
    for v in range(-40, 61, 10):
        c.path([(x - 0.08, Yr(v)), (x + 0.08, Yr(v))], color="ink", width=0.9 if v == 0 else 0.6)
    for v, lab in ((TOP - LAKE, "50"), (0, "0"), (BOTTOM - LAKE, "-25")):
        c.label((x + 0.12, Yr(v)), lab, pos="right", size="footnotesize", gap=1.5)
    c.text((x, Yr(60) + 0.25), "from the lake", pos="above", size="footnotesize")
