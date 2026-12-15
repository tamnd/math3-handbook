"""S10, Chapter 1, fig:bz-scales. Two scales that go on below zero: (a) the floors of a building, with two floors
under the ground, numbered -1 and -2; (b) heights above and below the sea, from 20 m to -40 m, with a bird, a boat,
a diver and a fish at their heights."""

from mhb.figlib import FULL, figure, tint
from s10kit_bz import vline

FLOORS = range(-2, 4)          # the floors of the building
H = 0.42                       # the height of one floor on the canvas
THINGS = [(12, "a bird"), (0, "a boat"), (-12, "a diver"), (-33, "a fish")]


@figure("s10-bz-scales", size=(FULL, 2.6), panels=2, ratios=(1, 1.2), share=True, alt="A building with floors 0 to 3 above the ground and floors -1 and -2 under it, and a depth scale from 20 to -40 metres with a bird at 12, a boat at 0, a diver at -12 and a fish at -33.")
def scales(a, b):
    # (a) the building: one box for each floor, the ground at y = 0
    w = 1.6
    for f in FLOORS:
        y = f * H
        fill = tint("accent", 0.88) if f < 0 else "white"
        a.polygon([(0, y), (w, y), (w, y + H), (0, y + H)], fill=fill, color="ink", width=0.6)
        a.label((w / 2, y + H / 2), f"{f}" if f >= 0 else f"{f}", pos="center", size="small")
    a.path([(-0.8, 0), (w + 0.8, 0)], color="ink", width=1.1)
    a.text((w + 0.85, 0.05), "ground", pos="above left", size="footnotesize")
    a.caption = "floors of a building"
    # (b) the sea: a scale of metres, the water under 0 tinted
    u = 0.045
    b.polygon([(0.3, 0), (3.6, 0), (3.6, -42 * u), (0.3, -42 * u)], fill=tint("accent", 0.92), color=None)
    Y = vline(b, -40, 20, unit=u, x=0.3, step=10, side="left", shade=False, over=0.25)
    b.path([(0.3, 0), (3.6, 0)], color="ink", width=0.9)
    for h, name in THINGS:
        b.point((1.4, Y(h)), color="accent", r=2.2)
        b.path([(0.38, Y(h)), (1.3, Y(h))], color="muted", width=0.4, dash="dotted")
        b.text((1.55, Y(h) + (0.16 if h == 0 else 0)), f"{name}, ${h}$ m", pos="right", size="footnotesize")
    b.caption = "heights above and below the sea"
