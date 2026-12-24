"""N12, Chapter 10, fig:schr-harmonics. Real spherical harmonics of degree 0, 1 and 2 on the unit sphere.

The sphere is seen by an orthographic camera. It is cut into strips along circles of latitude, at polar angles that
include those of the nodal circles, and into meridians that include the nodal great circles, so that the sign of
the function is constant on each cell. The visible cells where the function is positive are filled dark, over a
light disc, and runs of such cells along a strip are merged into one polygon. The nodal lines are drawn where
they face the camera. The program checks that the four polynomials are harmonic and that they vanish on the
nodal lines.
"""

import math

import numpy as np

from mhb.figlib import FULL, Camera, figure, tint

C3 = 1 / math.sqrt(3)
FUNS = {
    "a": (lambda x, y, z: 1 + 0 * x, []),
    "b": (lambda x, y, z: z, [math.pi / 2]),
    "c": (lambda x, y, z: x * x + y * y - 2 * z * z, [math.acos(C3), math.acos(-C3)]),
    "d": (lambda x, y, z: x * y, []),
}


def laplacian(f, p, h=1e-3):
    p = np.asarray(p, float)
    tot = 0.0
    for i in range(3):
        e = np.zeros(3)
        e[i] = h
        tot += f(*(p + e)) - 2 * f(*p) + f(*(p - e))
    return tot / (h * h)


for key, (f, _) in FUNS.items():
    for p in ((0.3, -0.5, 0.8), (1.1, 0.2, -0.4)):
        assert abs(laplacian(f, p)) < 1e-6
for th in np.linspace(0, 2 * math.pi, 50):
    assert abs(FUNS["c"][0](math.sqrt(2 / 3) * math.cos(th), math.sqrt(2 / 3) * math.sin(th), C3)) < 1e-12
    assert abs(FUNS["d"][0](0.0, math.cos(th), math.sin(th))) < 1e-15

ALT = ("Four spheres in a row. The first is dark all over. The second is dark above the equator and light below. "
       "The third is light in a band around the equator and dark in two caps around the poles, bounded by two "
       "circles of latitude. The fourth is cut by two great circles through the poles into four lunes, dark and "
       "light in turn.")

CAM = Camera(-55.0, 20.0)


def point(th, ph):
    return np.array([math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th)])


def sphere(c, key):
    f, nodal = FUNS[key]
    ths = sorted(set([round(v, 12) for v in list(np.linspace(0, math.pi, 25)) + nodal]))
    phs = np.linspace(0, 2 * math.pi, 73)
    c.circle((0, 0), 1.0, color=None, fill=tint("series1", 0.85))
    for i in range(len(ths) - 1):
        t0, t1 = ths[i], ths[i + 1]
        run = []
        for j in range(len(phs) + 1):
            if j < len(phs) - 1:
                tm, pm = (t0 + t1) / 2, (phs[j] + phs[j + 1]) / 2
                q = point(tm, pm)
                on = CAM.depth(q) > -0.08 and f(*q) > 0
            else:
                on = False
            if on:
                run.append(j)
            elif run:
                js = list(range(run[0], run[-1] + 2))
                top = [tuple(CAM.project(point(t0, phs[k]))) for k in js]
                bot = [tuple(CAM.project(point(t1, phs[k]))) for k in reversed(js)]
                c.polygon(top + bot, fill=tint("series1", 0.25), color=tint("series1", 0.25), width=0.3)
                run = []
    lines = [[point(t, p) for p in np.linspace(0, 2 * math.pi, 241)] for t in nodal]
    if key == "d":
        for p0 in (0.0, math.pi / 2, math.pi, 3 * math.pi / 2):
            lines.append([point(t, p0) for t in np.linspace(0, math.pi, 121)])
    for pts in lines:
        seg = []
        for q in pts + [None]:
            if q is not None and CAM.depth(q) >= 0:
                seg.append(tuple(CAM.project(q)))
            elif len(seg) > 1:
                c.path(seg, color="ink", width=0.6)
                seg = []
            else:
                seg = []
    c.circle((0, 0), 1.0, color="ink", width=0.5)


@figure("n12-schr-harmonics", size=(FULL, 1.6), panels=4, aspect="equal", share=True, alt=ALT)
def harmonics(a, b, c, d):
    for canvas, key in ((a, "a"), (b, "b"), (c, "c"), (d, "d")):
        sphere(canvas, key)
    a.caption = r"$1$"
    b.caption = r"$x_3$"
    c.caption = r"$x_1^2 + x_2^2 - 2x_3^2$"
    d.caption = r"$x_1 x_2$"
