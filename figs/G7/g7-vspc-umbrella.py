"""G7, Chapter 12, fig:vspc-umbrella. The map (u, v) -> (uv, u, v^2) from the plane to Whitney's umbrella x^2 = y^2 z.

The program checks the equation on the grid, and that (0, v) and (0, -v) have the same image.
"""

from mhb.figlib import FULL, figure, tint

N, M, V = 5, 8, 1.2
nu = lambda u, v: (u * v, u, v * v)
us = [-1 + i / N for i in range(2 * N + 1)]
vs = [-V + V * j / M for j in range(2 * M + 1)]
for u in us:
    for v in vs:
        x, y, z = nu(u, v)
        assert abs(x * x - y * y * z) < 1e-12
W = 0.9
assert nu(0, W) == nu(0, -W)

ALT = ("On the left a plane with the coordinates u and v, the line u = 0 and two marked points v and -v on it. An arrow nu goes "
       "to the right, to a surface in space. Its two sheets cross along a vertical half line, and one point of this line "
       "is marked. Below the surface the line goes on, and this part is dashed.")


@figure("g7-vspc-umbrella", size=(FULL, 2.7), panels=2, share=False, ratios=(0.8, 1.2), view=(-28, 20), alt=ALT)
def umbrella(a, b):
    a.polygon([(-1, -V), (1, -V), (1, V), (-1, V)], fill=tint("accent", 0.85), color="muted", width=0.5)
    a.segment((0, -V), (0, V), color="accent", width=1.4)
    a.label((0, V), "u = 0", pos="above", size="footnotesize")
    a.point((0, W), "(0, v)", pos="right", color="ink", size="footnotesize")
    a.point((0, -W), "(0, -v)", pos="right", color="ink", size="footnotesize")
    a.arrow((1.25, 0), (1.95, 0), color="ink", width=0.7)
    a.label((1.6, 0), r"\nu", pos="above", size="footnotesize")
    # the sheets meet only along edges of the patches, so the order of the middles is the order of depth
    quads = [([nu(u0, v0), nu(u1, v0), nu(u1, v1), nu(u0, v1)], v0 < -1e-9)
             for u0, u1 in zip(us, us[1:]) for v0, v1 in zip(vs, vs[1:])]
    quads.sort(key=lambda q: float(b.camera.depth([sum(p[i] for p in q[0]) / 4 for i in range(3)])))
    for pts, back in quads:
        b.path(pts, color=tint("accent", 0.45), width=0.2, closed=True, fill=tint("accent", 0.8 if back else 0.62), opacity=0.9)
    b.segment((0, 0, 0), (0, 0, V * V), color="accent", width=1.4)
    b.segment((0, 0, 0), (0, 0, -0.75), color="accent", width=1.2, dash="dashed")
    b.point(nu(0, W), color="ink")
    b.label(nu(0, W), "(0, 0, v^2)", pos="right", gap=5, size="footnotesize", halo=True)
    b.label((0, 0, -0.75), "z < 0", pos="right", size="footnotesize")
