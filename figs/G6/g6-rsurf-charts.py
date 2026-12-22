"""G6, Chapter 1, fig:rsurf-charts. Two overlapping charts of a surface and their transition map.

The surface X is a blob with two overlapping discs U_1 and U_2 on it, and the overlap is shaded. Below it are two
copies of C. The chart phi_1 is a translation of U_1, so phi_1(U_1) is a disc; the chart phi_2 is a translation of U_2
followed by g(u) = u + 0.35 u^2, so phi_2(U_2) is a bent disc. The shaded sets are the images of U_1 cap U_2, computed
from its boundary, and an arrow phi_2 o phi_1^{-1} joins them. The program checks that Re g' > 0 on the disc of
U_2, so g is univalent there (the theorem of Noshiro and Warschawski) and phi_2 is a chart, that the two discs
overlap without one containing the other, and that both lie inside the blob.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

C1, C2, RU = complex(-0.42, 2.38), complex(0.42, 2.44), 0.56
A = 0.35
P1, P2 = complex(-1.75, 0.45), complex(1.75, 0.45)      # the centres of the images
assert abs(C1 - C2) < 2 * RU and abs(C1 - C2) > 0
assert all((1 + 2 * A * RU * complex(math.cos(t), math.sin(t))).real > 0 for t in np.linspace(0, 2 * math.pi, 361))


def blob(t):
    r = 1 + 0.1 * math.cos(2 * t) + 0.06 * math.sin(3 * t)
    return complex(1.55 * r * math.cos(t), 2.4 + 0.78 * r * math.sin(t))


BLOB = [blob(t) for t in np.linspace(0, 2 * math.pi, 241)]


def in_blob(z):
    th = math.atan2((z.imag - 2.4) / 0.78, z.real / 1.55)
    b = blob(th)
    return abs(z - complex(0, 2.4)) < abs(b - complex(0, 2.4)) - 1e-3


for cc in (C1, C2):
    assert all(in_blob(cc + RU * complex(math.cos(t), math.sin(t))) for t in np.linspace(0, 2 * math.pi, 73))


def phi1(z):
    return z - C1 + P1


def phi2(z):
    u = z - C2
    return u + A * u * u + P2


def lens():
    """The boundary of U_1 cap U_2, counterclockwise: the arc of each circle that lies in the other disc."""
    d = C2 - C1
    al, be = math.atan2(d.imag, d.real), math.acos(abs(d) / (2 * RU))
    arc1 = [C1 + RU * complex(math.cos(t), math.sin(t)) for t in np.linspace(al - be, al + be, 61)]
    arc2 = [C2 + RU * complex(math.cos(t), math.sin(t)) for t in np.linspace(al + math.pi - be, al + math.pi + be, 61)]
    assert abs(arc1[-1] - arc2[0]) < 1e-12 and abs(arc2[-1] - arc1[0]) < 1e-12
    return arc1 + arc2[1:-1]


LENS = lens()


def xy(zs):
    return [(z.real, z.imag) for z in zs]


def circ(c, r, f=lambda z: z, n=181):
    return [f(c + r * complex(math.cos(t), math.sin(t))) for t in np.linspace(0, 2 * math.pi, n)]


ALT = ("At the top, a rounded surface X with two overlapping discs U 1 and U 2 on it; their overlap is shaded. "
       "Below, two rectangles, each a copy of the complex plane. An arrow phi 1 goes down from U 1 to a disc in the "
       "left rectangle, and an arrow phi 2 goes down from U 2 to a bent disc in the right rectangle. In each image "
       "the part that comes from the overlap is shaded, and an arrow phi 2 after phi 1 inverse goes from the left "
       "shaded set to the right one.")


@figure("g6-rsurf-charts", size=(FULL * 0.85, 2.95), alt=ALT)
def plot(c):
    c.region(xy(BLOB), color="muted", k=0.93, edge="ink", width=0.8)
    c.region(xy(LENS), color="accent", k=0.6)
    c.path(xy(circ(C1, RU)), color="ink", width=0.7)
    c.path(xy(circ(C2, RU)), color="ink", width=0.7)
    c.label((C1.real - 0.3, C1.imag + 0.05), "U_1", pos="center", size="footnotesize")
    c.label((C2.real + 0.3, C2.imag + 0.05), "U_2", pos="center", size="footnotesize")
    c.label((1.72, 2.8), "X", pos="right")
    for cen in (P1, P2):
        x0, y0 = cen.real - 1.05, cen.imag - 0.78
        c.polygon([(x0, y0), (x0 + 2.1, y0), (x0 + 2.1, y0 + 1.56), (x0, y0 + 1.56)], color="muted", width=0.6)
        c.label((x0 + 2.1, y0 + 1.56), r"\mathbb{C}", pos="below left", size="footnotesize")
    c.region(xy([phi1(z) for z in LENS]), color="accent", k=0.6)
    c.path(xy(circ(C1, RU, phi1)), color="ink", width=0.7)
    c.region(xy([phi2(z) for z in LENS]), color="accent", k=0.6)
    c.path(xy(circ(C2, RU, phi2)), color="ink", width=0.7)
    c.label((P1.real, P1.imag - 0.78), r"\varphi_1(U_1 \cap U_2)", pos="below", size="footnotesize")
    c.label((P2.real, P2.imag - 0.78), r"\varphi_2(U_1 \cap U_2)", pos="below", size="footnotesize")
    c.arrow((C1.real - 0.45, C1.imag - 0.5), (P1.real - 0.15, P1.imag + 0.62), label=r"\varphi_1", pos="left",
            at=0.5)
    c.arrow((C2.real + 0.45, C2.imag - 0.5), (P2.real + 0.15, P2.imag + 0.62), label=r"\varphi_2", pos="right",
            at=0.5)
    m1 = phi1(complex(0.0, 2.41))
    m2 = phi2(complex(0.0, 2.41))
    c.point((m1.real, m1.imag), r=1.4, color="accent")
    c.arrow((m1.real, m1.imag), (m2.real, m2.imag), color="accent", width=1.0)
    c.label(((m1.real + m2.real) / 2, (m1.imag + m2.imag) / 2 + 0.05), r"\varphi_2 \circ \varphi_1^{-1}",
            pos="above", size="footnotesize", halo=True)
