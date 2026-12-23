"""G17, Chapter 5, fig:gend-tree.

Left: three nested cuts C, D, E. Each line is the boundary of a cut, and the arrow points to the side C, D or E. The
sides C*, D*, E* are disjoint. Right: the three edges of the structure tree with the common vertex [C] = [D] = [E].
"""

import math

from mhb.figlib import FULL, figure, tint

R = 2.0
CUTS = [(90, "C"), (210, "D"), (330, "E")]
HALF_ANGLE = 42


def polar(r, deg):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


ALT = ("Left: a disc. Three lines cut off three pieces C star, D star and E star at its border. An arrow leads from each "
       "line into the region in the middle. Right: three edges of a tree with the names C, D and E. Their arrows point to "
       "the common vertex in the middle, and further edges leave the outer ends.")


@figure("g17-gend-tree", size=(FULL, 2.35), panels=2, share=True, alt=ALT)
def tree(a, b):
    for canvas in (a, b):
        canvas.view(-2.6, 2.6, -2.1, 2.1)
    a.circle((0, 0), R, color="muted", width=0.7)
    for deg, name in CUTS:
        rim = [polar(R, deg - HALF_ANGLE + 2 * HALF_ANGLE * i / 24) for i in range(25)]
        a.path(rim, color=None, closed=True, fill=tint("ink", 0.88))
        a.path([rim[0], rim[-1]], color="accent", width=1.6)
        foot = R * math.cos(math.radians(HALF_ANGLE))
        a.arrow(polar(foot, deg), polar(foot - 0.62, deg), color="accent", width=1.1)
        a.label(polar(foot - 0.3, deg), name, pos=deg + 90 if deg != 90 else 0, color="accent", gap=5)
        a.label(polar((R + foot) / 2 + 0.02, deg), name + "^*", pos="center")
        far = polar(1.45, deg)
        b.arrow(far, polar(0.12, deg), color="accent", width=1.4)
        b.label(polar(0.75, deg), name, pos={90: 0, 210: 120, 330: 60}[deg], color="accent", gap=4)
        for s in (-38, 38):
            b.path([far, (far[0] + 0.55 * math.cos(math.radians(deg + s)), far[1] + 0.55 * math.sin(math.radians(deg + s)))],
                   color="muted", width=0.8)
        b.point(far, color="ink", r=2.0)
        b.label(far, f"[{name}^*]", pos={90: 0, 210: 100, 330: 80}[deg], gap=5)
    b.point((0, 0), color="ink", r=2.4)
    b.label((0, -0.9), "[C] = [D] = [E]", pos="center")
