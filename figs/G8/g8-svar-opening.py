"""G8, Chapter 7, fig:svar-opening.

(a) The arc of the length L = 4 on the equator of the unit sphere, and the curves at the height eps sin(pi t/L) over it, for
eps = 0.2, 0.4 and 0.6. Hidden parts are thin. (b) The length of these curves as a function of eps, by the rule of
Simpson with 2000 steps, and the parabola 4 - (1 - pi^2/16) eps^2.

The program checks the lengths 3.985, 3.941 and 3.872 and the coefficient 0.383.
"""

import math

import numpy as np

from g8lcckit import Scene, grid, sphere
from g8rcurkit import Plot
from g8svarkit import draw_curve, simpson
from mhb.figlib import FULL, figure

L = 4.0
C = 1 - math.pi ** 2 / 16
assert abs(C - 0.38315) < 1e-4


def length(eps):
    def speed(t):
        u, du = eps * math.sin(math.pi * t / L), eps * math.pi / L * math.cos(math.pi * t / L)
        return math.sqrt(du ** 2 + math.cos(u) ** 2)
    return simpson(speed, 0, L)


def curve(eps, n=120):
    out = []
    for t in np.linspace(0, L, n + 1):
        u, s = eps * math.sin(math.pi * t / L), t - L / 2
        out.append((math.cos(u) * math.cos(s), math.cos(u) * math.sin(s), math.sin(u)))
    return out


EPS = ((0.2, "3.985", "series2"), (0.4, "3.941", "series3"), (0.6, "3.872", "series4"))
for e, text, _ in EPS:
    assert abs(length(e) - float(text)) < 6e-4
ALT = ("On the left a sphere with a long arc of its equator and three curves with the same ends, which run higher and higher over "
       "it. On the right a curve that falls slowly from 4 with three points on it, and a dashed parabola a little below it.")


@figure("g8-svar-opening", size=(FULL, 2.5), panels=2, ratios=(1.0, 1.15), share=False, view=(0, 62), alt=ALT)
def picture(a, b):
    b.camera = None
    s = Scene(a)
    s.surface(grid(sphere, 0, math.pi, 0, 2 * math.pi, 18, 36), color="light", width=0.05, k=(0.35, 0.95))
    s.draw()
    eye = np.array(s.cam.eye)
    for e, _, color in EPS:
        draw_curve(a, curve(e), eye, color=color, width=1.2, back=color)
    draw_curve(a, curve(0), eye, color="ink", width=1.6, back="ink")
    for end in (curve(0)[0], curve(0)[-1]):
        a.point(end, r=1.7)
    p = Plot(b, (0, 0.8), (3.7, 4.03), xlabel=r"\varepsilon", ylabel="L", W=3.0, H=2.2,
             xticks=[(e, f"{e}") for e, _, _ in EPS], yticks=[(y, f"{y}") for y in (3.7, 3.8, 3.9)] + [(4, "4")])
    p.f(lambda e: 4 - C * e * e, 0, 0.8, color="muted", width=0.9, dash="dashed")
    p.f(length, 0, 0.8, n=40, color="series1", width=1.2)
    p.dot((0, 4), r=1.8)
    for e, text, color in EPS:
        p.dot((e, length(e)), r=1.8, color=color)
        p.label((e, length(e)), text, pos="above right", color=color, gap=2)
