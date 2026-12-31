"""D9, Chapter 10, fig:mjst-boundary. Two sets in the plane with the same Gaussian measure a = 0.3, and their layers
A_t minus A for t = 0.3. Panel (a): the halfspace H = {x_1 <= s} with s = Phi^{-1}(0.3) = -0.5244, and the strip
s < x_1 < s + t. Panel (b): the disc D = {|x| <= R} round 0 with R = sqrt(2 ln(1/0.7)) = 0.8446, and the ring
R < |x| < R + t. The dotted circles of radius 1 and 2 mark where the Gaussian mass lies.

The program checks the measures: gamma_2(H) = gamma_2(D) = 0.3; the strip has the measure Phi(s + t) - Phi(s) =
0.1113, the ring has exp(-R^2/2) - exp(-(R + t)^2/2) = 0.1806; and the boundary measures, the limits of these
quotients by t, are phi(s) = 0.34769 and R exp(-R^2/2) = 0.59122. A sum over a grid of step 0.01 checks the two
measures of the layers once more (to 2e-3).
"""

import math

import numpy as np

from mhb.figlib import figure, style


def Phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def phi(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


A, T = 0.3, 0.3
lo, hi = -5.0, 5.0
while hi - lo > 1e-14:
    mid = (lo + hi) / 2
    if Phi(mid) < A:
        lo = mid
    else:
        hi = mid
S = (lo + hi) / 2
R = math.sqrt(2 * math.log(1 / (1 - A)))
STRIP = Phi(S + T) - Phi(S)
RING = math.exp(-R * R / 2) - math.exp(-(R + T) ** 2 / 2)
assert abs(S + 0.5244) < 1e-4 and abs(R - 0.8446) < 1e-4
assert abs(1 - math.exp(-R * R / 2) - A) < 1e-12
assert abs(STRIP - 0.1113) < 1e-4 and abs(RING - 0.1806) < 1e-4
assert abs(phi(S) - 0.34769) < 1e-5 and abs(R * math.exp(-R * R / 2) - 0.59122) < 1e-5

g = np.arange(-8, 8, 0.01) + 0.005
X, Y = np.meshgrid(g, g)
W = np.exp(-(X * X + Y * Y) / 2) / (2 * math.pi) * 1e-4
RAD = np.sqrt(X * X + Y * Y)
assert abs(W[(X > S) & (X < S + T)].sum() - STRIP) < 2e-3
assert abs(W[(RAD > R) & (RAD < R + T)].sum() - RING) < 2e-3

L = 2.5
ANG = np.linspace(0, 2 * math.pi, 145)


def disc(r):
    return [(r * math.cos(u), r * math.sin(u)) for u in ANG]


ALT = ("Two square panels from -2.5 to 2.5 in both coordinates, with dotted circles of radius 1 and 2 round the "
       "origin. Left: the half-plane left of the vertical line x_1 = -0.52 is lightly shaded, and a strip of width "
       "0.3 to the right of that line is shaded darker. Right: a disc of radius 0.84 round the origin is lightly "
       "shaded, and a ring of width 0.3 round it is shaded darker. Both sets have Gaussian measure 0.3; the ring "
       "lies where the mass is dense and has the larger measure.")


@figure("d9-mjst-boundary", size=(5.0, 2.45), panels=2, alt=ALT)
def draw(a, b):
    for p in (a, b):
        p.view(-L, L, -L, L)
        for r in (1, 2):
            p.circle((0, 0), r, color="muted", width=style.CONSTR, dash="dotted")
        p.axes(-L, L, -L, L, xlabel="x_1", ylabel="x_2", xticks=[2] if p is a else [-2, 2],
               yticks=[] if p is a else [-2, 2], zero="", over=0.05, halo=("x-2", "x2", "y-2", "y2"))
    a.region([(-L, -L), (S, -L), (S, L), (-L, L)], color="accent", k=style.REGION)
    a.region([(S, -L), (S + T, -L), (S + T, L), (S, L)], color="accent", k=style.REGION_STRONG)
    a.segment((S, -L), (S, L), color="accent", width=style.CURVE)
    a.label((-1.7, -1.9), "H", pos="center")
    b.region(disc(R + T), color="accent", k=style.REGION_STRONG)
    b.region(disc(R), color="accent", k=style.REGION)
    b.circle((0, 0), R, color="accent", width=style.CURVE)
    b.label((0.38, -0.32), "D", pos="center")
