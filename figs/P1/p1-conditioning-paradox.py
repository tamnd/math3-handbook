"""P1, Chapter 8, fig:ce-paradox. The paradox of Borel and Kolmogorov.

A point is uniform on the unit sphere, with the longitude L and the latitude F; the pair has the density
cos(f) / (4 pi). Panels (a) and (b) show the sphere from the azimuth -35 degrees and the elevation 20 degrees, in an
orthographic view, with eps = 0.18. Panel (a): the band |F| < eps around the equator. Panel (b): the wedges |L| < eps
and |L + pi| < eps around the meridian circle L = 0 or pi. Panel (c): the two limit densities along the great
circle, against the angle psi from the equator: 1 / (2 pi) for the band and |cos psi| / 4 for the wedges. The
program checks both conditional laws for a small eps with the midpoint rule, and that both densities have the
total 1 on the circle.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style, tint

EPS = 0.18
AZ, EL = math.radians(-35), math.radians(20)
D = np.array([math.cos(EL) * math.cos(AZ), math.cos(EL) * math.sin(AZ), math.sin(EL)])
R = np.array([-math.sin(AZ), math.cos(AZ), 0.0])
W = np.cross(D, R)

n = 4000
mid = (np.arange(n) + 0.5) / n
# given |F| < e, the longitude has the density (int cos f df / 4 pi) / sin e = 1 / (2 pi)
e = 1e-3
phis = -e + 2 * e * mid
band = np.sum(np.cos(phis)) * 2 * e / n / (4 * math.pi) / math.sin(e)
assert abs(band - 1 / (2 * math.pi)) < 1e-9
# given |L| < e or |L + pi| < e (probability 2e/pi), the latitude has the density 4e cos f / (4 pi) / (2e / pi)
f = 0.7
assert abs((4 * e * math.cos(f) / (4 * math.pi)) / (2 * e / math.pi) - math.cos(f) / 2) < 1e-12
psi = -math.pi + 2 * math.pi * mid
assert abs(np.sum(np.abs(np.cos(psi)) / 4) * 2 * math.pi / n - 1) < 1e-6
assert abs(2 * math.pi * (1 / (2 * math.pi)) - 1) < 1e-12


def sph(lam, phi):
    return np.array([math.cos(phi) * math.cos(lam), math.cos(phi) * math.sin(lam), math.sin(phi)])


def scr(p):
    return (float(p @ R), float(p @ W))


def visible(p):
    return p @ D > 0


def patches(c, cells):
    col = tint("accent", 0.35)
    for (l0, l1, f0, f1) in cells:
        if visible(sph((l0 + l1) / 2, (f0 + f1) / 2)):
            q = [scr(sph(l0, f0)), scr(sph(l1, f0)), scr(sph(l1, f1)), scr(sph(l0, f1))]
            c.polygon(q, fill=col, color=col, width=0.3)


def circle_on_sphere(c, pts, color="accent", width=style.CURVE):
    for a, b in zip(pts[:-1], pts[1:]):
        if visible((a + b) / 2):
            c.segment(scr(a), scr(b), color=color, width=width)
        else:
            c.segment(scr(a), scr(b), color="muted", width=style.GRID)


def sphere(c):
    c.circle((0, 0), 1, color="ink", width=style.VECTOR)


ALT = ("Three panels. (a) A sphere with a coloured band of even width around the equator. (b) The same sphere with "
       "a coloured wedge around a meridian, wide at the equator and pinched to points at the poles. (c) Against the "
       "angle psi from minus pi to pi, a flat line at 1 over 2 pi for the band and a curve |cos psi| / 4 for the "
       "wedges, highest at 0 and plus or minus pi and zero at plus or minus pi over 2.")


@figure("p1-conditioning-paradox", size=(FULL, 2.2), panels=3, share=False, ratios=(1, 1, 1.5), alt=ALT)
def paradox(a, b, c):
    c.aspect = "auto"
    ls = np.linspace(-math.pi, math.pi, 73)
    patches(a, [(l0, l1, -EPS, EPS) for l0, l1 in zip(ls[:-1], ls[1:])])
    sphere(a)
    circle_on_sphere(a, [sph(l, 0) for l in ls])
    a.caption = r"$|\Phi| < \varepsilon$"
    fs = np.linspace(-math.pi / 2, math.pi / 2, 37)
    cells = [(l - EPS, l + EPS, f0, f1) for l in (0.0, math.pi) for f0, f1 in zip(fs[:-1], fs[1:])]
    patches(b, cells)
    sphere(b)
    ts = np.linspace(-math.pi, math.pi, 145)
    circle_on_sphere(b, [np.array([math.cos(t), 0.0, math.sin(t)]) for t in ts])
    b.caption = r"$|\Lambda| < \varepsilon$"
    c.axes(-math.pi, math.pi, 0, 0.3, xlabel=r"\psi", ylabel="", origin=(-math.pi, 0),
           xticks=[-math.pi, -math.pi / 2, 0, math.pi / 2, math.pi],
           xticklabels=[r"-\pi", r"-\tfrac\pi2", "0", r"\tfrac\pi2", r"\pi"], yticks=[0.1, 0.2, 0.3],
           yticklabels=["0.1", "0.2", "0.3"])
    c.segment((-math.pi, 1 / (2 * math.pi)), (math.pi, 1 / (2 * math.pi)), color="ink", width=style.CURVE,
              dash="dashed")
    c.function(lambda t: abs(math.cos(t)) / 4, -math.pi, math.pi, n=240, color="accent", width=style.CURVE)
    c.label((-math.pi / 2, 1 / (2 * math.pi)), r"\tfrac{1}{2\pi}", pos="above", size="footnotesize")
    c.label((math.pi / 2, 0.29), r"\tfrac14 |\cos \psi|", pos="center", size="footnotesize", color="accent")
    c.caption = "densities on the circle"
