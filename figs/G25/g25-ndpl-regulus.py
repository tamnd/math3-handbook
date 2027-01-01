"""G25, Chapter 6, fig:ndpl-regulus. The two families of lines on the quadric x^2 + y^2 = z^2 + 1.

The lines (cos u - t sin u, sin u + t cos u, t) form one family and (cos u + t sin u, sin u - t cos u, t) the other.
The program checks that the points lie on the quadric. The view projects (x, y, z) to (x + 0.25 y, z + 0.3 y).
"""

import math

from mhb.figlib import FULL, figure

T = 1.25
N = 12


def first(u, t):
    return (math.cos(u) - t * math.sin(u), math.sin(u) + t * math.cos(u), t)


def second(u, t):
    return (math.cos(u) + t * math.sin(u), math.sin(u) - t * math.cos(u), t)


for u in range(N):
    for t in (-T, 0.3, T):
        for p in (first(2 * math.pi * u / N, t), second(2 * math.pi * u / N, t)):
            assert abs(p[0] ** 2 + p[1] ** 2 - p[2] ** 2 - 1) < 1e-12


def view(p):
    return (p[0] + 0.25 * p[1], p[2] + 0.3 * p[1])


ALT = ("A hyperboloid of one sheet, drawn with its waist circle and two circles at the top and the bottom. Twelve straight "
       "lines of one family in the accent colour lean one way, and twelve lines of the other family in grey lean the "
       "other way.")


@figure("g25-ndpl-regulus", size=(FULL * 0.6, 3.0), alt=ALT)
def plot(a):
    r = math.sqrt(1 + T * T)
    for rad, z in ((1.0, 0.0), (r, T), (r, -T)):
        pts = [view((rad * math.cos(2 * math.pi * k / 96), rad * math.sin(2 * math.pi * k / 96), z)) for k in range(97)]
        a.path(pts, color="ink", width=0.5)
    for u in range(N):
        w = 2 * math.pi * (u + 0.5) / N
        a.segment(view(second(w, -T)), view(second(w, T)), color="muted", width=0.6)
    for u in range(N):
        w = 2 * math.pi * u / N
        a.segment(view(first(w, -T)), view(first(w, T)), color="accent", width=0.9)
