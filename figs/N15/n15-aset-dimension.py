"""N15, Chapter 8, fig:aset-dimension. The cone xy = z^2: four ways to find the number 2 at the point 0.

Panel 2 shows z = sqrt(xy) and z = -sqrt(xy) over a square. In panels 3 and 4 the vertical axis is u = (x + y)/2, and
the cone is u^2 = v^2 + z^2 with v = (x - y)/2.
"""

import numpy as np

from mhb.figlib import FULL, Camera, figure, tint

CAM = Camera(-40, 18)
CONE = Camera(-90, 14)
G = np.linspace(0, 1, 7) ** 2


def sheet(x, y, sign):
    p = np.array([x, y, sign * np.sqrt(x * y)])
    assert np.isclose(p[0] * p[1], p[2] ** 2)
    return p


def cone(u, angle):
    """The point with x = u + v, y = u - v in the coordinates (v, z, u)."""
    v, z = u * np.cos(angle), u * np.sin(angle)
    assert np.isclose((u + v) * (u - v), z * z)
    return np.array([v, z, u])


def draw_cone(c):
    rim = {s: np.array([cone(s, w) for w in np.linspace(0, 2 * np.pi, 73)]) for s in (1, -1)}
    k = np.sin(np.radians(14)) / np.cos(np.radians(14))
    w = np.arcsin(-k)                      # the lines of the cone where the direction of view is tangent
    for s in (1, -1):
        sides = [CONE.project(cone(s, t)) for t in (w, np.pi - w)]
        c.region(np.array([(0, 0), *sides]), k=0.8)
        c.region(CONE.project(rim[s]), k=0.8)
        for q in sides:
            c.segment((0, 0), q, color="ink", width=0.7)
        c.path(CONE.project(rim[s]), color="ink", width=0.7)


ALT = ("Four panels. First, three ideals of a ring one above the other with lines between them. Second, a square in a "
       "plane with one sheet above it and one below, and a vertical line that meets each sheet in one point. Third, a "
       "double cone with a point on it and a small flat piece of a plane there. Fourth, the double cone with two "
       "lines on it that meet in 0.")


@figure("n15-aset-dimension", size=(FULL, 2.0), panels=4, share=False, alt=ALT)
def draw(a, b, c, d):
    for k, name in enumerate(("(0)", "(x, z)", "(x, y, z)")):
        a.label((0, k), name, pos="center")
    for k in (0, 1):
        a.segment((0, k + 0.25), (0, k + 0.75), color="ink", width=0.8)
    a.view(-0.8, 0.8, -0.4, 2.4)
    for sign in (-1, 0, 1):
        if sign == 0:
            b.polygon(CAM.project(np.array([(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)])), color="ink", width=0.7,
                      fill="white", opacity=0.6)
            continue
        cells = [np.array([sheet(x, y, sign) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))])
                 for x0, x1 in zip(G, G[1:]) for y0, y1 in zip(G, G[1:])]
        for q in sorted(cells, key=lambda q: CAM.depth(q.mean(axis=0))):
            b.path(CAM.project(q), closed=True, color="muted", width=0.3, fill=tint("accent", 0.8), opacity=0.85)
    x, y = 0.75, 0.6
    b.segment(CAM.project(sheet(x, y, -1)), CAM.project(sheet(x, y, 1)), color="ink", width=0.8, dash="dashed")
    b.point(CAM.project((x, y, 0)), color="ink", r=1.6, hollow=True)
    for sign in (1, -1):
        b.point(CAM.project(sheet(x, y, sign)), color="ink", r=1.8)
    for cone_panel in (c, d):
        draw_cone(cone_panel)
        cone_panel.view(-1.25, 1.25, -1.35, 1.6)
    w = np.radians(-60)
    p, r = cone(0.62, w), cone(1, w)
    t = np.array([-np.sin(w), np.cos(w), 0])
    patch = [p + i * 0.42 * t + j * 0.24 * r for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    normal = np.array([p[0], p[1], -p[2]])
    assert all(np.isclose(normal @ (q - p), 0) for q in patch)
    c.polygon(CONE.project(np.array(patch)), color="ink", width=0.8, fill="white", opacity=0.8)
    c.point(CONE.project(p), color="ink", r=1.8)
    for angle, name in ((np.pi, "x = 0"), (0, "y = 0")):
        ends = [CONE.project(cone(s, angle)) for s in (-1, 1)]
        d.segment(*ends, color="accent", width=1.6)
        d.label(ends[1], name, pos="above", size="footnotesize", gap=6)
    d.point((0, 0), color="ink", r=2.4)
    a.caption = "prime ideals"
    b.caption = "two sheets"
    c.caption = "regular point"
    d.caption = "two equations"
