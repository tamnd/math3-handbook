"""G12, Chapter 7, fig:pewe-frobenius.

Left: the weights j = -2, ..., 2 of V_4 for the turns about the z axis, with the weight 0 marked. Right: the function
P_2(z) on the sphere, which belongs to the fixed vector; the part where it is positive, |z| > 1/sqrt(3), is shaded.

The program checks the character of V_4 at three angles, and that the mean of exp(-ij t) chi(t) finds each weight once.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = np.arange(16) / 16 * 2 * math.pi
CHI = sum(np.exp(1j * j * T) for j in range(-2, 3))
for t in (0.4, 1.1, 2.9):
    assert abs(sum(np.exp(1j * j * t) for j in range(-2, 3)) - math.sin(2.5 * t) / math.sin(t / 2)) < 1e-12
for j in range(-4, 5):
    assert abs((CHI * np.exp(-1j * j * T)).mean() - (abs(j) <= 2)) < 1e-12
Z = 1 / math.sqrt(3)
RHO = math.sqrt(1 - Z * Z)
assert abs(3 * Z * Z - 1) < 1e-12
E = math.radians(20)
ALT = ("Left: five points on a line, from the weight -2 to 2, with the weight 0 filled. Right: a sphere whose upper and "
       "lower caps are shaded.")


def flat(x, y, z):
    return (y, -x * math.sin(E) + z * math.cos(E))


def ring(z, t):
    return flat(RHO * math.cos(t), RHO * math.sin(t), z)


@figure("g12-pewe-frobenius", size=(FULL, 2.2), panels=2, share=False, ratios=(1.35, 1.0), alt=ALT)
def picture(l, r):
    l.path([(-2.5, 0), (2.5, 0)], color="muted", width=0.7)
    for j in range(-2, 3):
        l.point((j, 0), color="ink" if j else "accent", hollow=j != 0, r=3.0)
        s = "1" if j == 0 else ("e^{%si\\theta}" % {1: "", -1: "-", 2: "2", -2: "-2"}[j])
        l.label((j, 0), s, pos="below", gap=6, color="ink" if j else "accent")
    l.label((0, 0), "v_0", pos="above", gap=6, color="accent")
    l.path([(0, 0.65), (0, 1.1)], color=None)
    # the caps: the upper one is seen as a whole, the lower one between its front arc and the outline
    top = [ring(Z, t) for t in np.linspace(0, 2 * math.pi, 121)]
    hidden = math.asin(Z / math.cos(E))
    arc = np.linspace(hidden, math.pi - hidden, 60)
    cut = math.acos(Z * math.tan(E) / RHO)
    back = np.linspace(-(math.pi - cut), math.pi - cut, 80)
    r.region([ring(Z, t) for t in back] + [(math.cos(s), math.sin(s)) for s in arc], k=0.82)
    front = np.linspace(-cut, cut, 80)
    r.region([ring(-Z, t) for t in front] + [(math.cos(s), -math.sin(s)) for s in arc], k=0.82)
    assert math.dist(ring(-Z, cut), (math.cos(hidden), -math.sin(hidden))) < 1e-9
    assert math.dist(ring(Z, math.pi - cut), (math.cos(hidden), math.sin(hidden))) < 1e-9
    assert len(top) == 121
    r.path([ring(Z, t) for t in back], color="accent", width=1.0)
    r.path([ring(Z, t) for t in np.linspace(math.pi - cut, math.pi + cut, 30)], color="accent", width=0.6, dash="dashed")
    r.path([ring(-Z, t) for t in front], color="accent", width=1.0)
    r.path([ring(-Z, t) for t in np.linspace(cut, 2 * math.pi - cut, 60)], color="accent", width=0.6, dash="dashed")
    r.circle((0, 0), 1, color="ink", width=1.0)
    r.path([flat(0, 0, 1), flat(0, 0, 1.35)], color="ink", width=0.8, arrow="->")
    r.label(flat(0, 0, 1.35), "z", pos="right", gap=2.5)
    r.point(flat(0, 0, 1), r=1.6)
    r.label((0, 0), "P_2(z) < 0", pos="center", size="footnotesize")
    r.label((0.0, 0.72), "+", pos="center", size="footnotesize", color="accent")
