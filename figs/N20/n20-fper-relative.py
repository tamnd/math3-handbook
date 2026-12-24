"""N20, Chapter 6, fig:fper-relative. A chord of a disc, and the quotient |E|^(1/2) / P(E; B) for all chords.

The program compares the area r^2 (a - sin a cos a) with a sum over strips, and checks the value 0.6267 for a diameter and that the
quotient increases with the half-angle.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint


def quotient(a):
    return np.sqrt(a - np.sin(a) * np.cos(a)) / (2 * np.sin(a))


AL = math.pi / 3
h = np.linspace(math.cos(AL), 1, 200001)
strip = (2 * np.sqrt(1 - ((h[1:] + h[:-1]) / 2) ** 2) * np.diff(h)).sum()
assert abs(strip - (AL - math.sin(AL) * math.cos(AL))) < 1e-6
grid = np.linspace(0.02, math.pi / 2, 400)
assert np.all(np.diff(quotient(grid)) > 0) and quotient(grid)[0] < 0.1
assert abs(quotient(math.pi / 2) - 0.6267) < 5e-5 and abs(0.5 * math.sqrt(math.pi / 2) - 0.6267) < 5e-5
ALT = ("In (a) a disc B. A vertical chord cuts off a smaller part E on the right. Two radii to the ends of the chord make the angle "
       "2 alpha. In (b) the graph of the quotient over alpha from 0 to 90 degrees. It rises from 0 to 0.627.")


@figure("n20-fper-relative", size=(FULL * 0.95, 2.2), panels=2, share=False, ratios=(1, 1.3), alt=ALT)
def draw(a, b):
    t = np.linspace(-AL, AL, 61)
    a.path(np.stack([np.cos(t), np.sin(t)], axis=1), closed=True, color=None, width=0, fill=tint("accent", 0.8), layer=1)
    a.circle((0, 0), 1, color="muted", width=0.8)
    p, q = (math.cos(AL), math.sin(AL)), (math.cos(AL), -math.sin(AL))
    a.segment(p, q, color="accent", width=1.6)
    a.segment((0, 0), p, color="ink", width=0.5, dash="dashed")
    a.segment((0, 0), q, color="ink", width=0.5, dash="dashed")
    a.angle((0, 0), q, p, r=9)
    a.label((0.1, 0), r"2\alpha", pos="right", gap=6)
    a.point((0, 0))
    a.label((0.75, 0), "E", pos="center")
    a.label((-0.55, 0), r"B \setminus E", pos="center")
    b.aspect = "auto"
    b.axes(0, 90, 0, 0.7, xlabel=r"\alpha", ylabel="", xticks=[30, 60, 90], yticks=[0.2, 0.4, 0.6], over=0.06,
           xticklabels=[r"30^\circ", r"60^\circ", r"90^\circ"])
    s = np.radians(np.linspace(0.05, 90, 91))
    b.path(np.stack([np.degrees(s), quotient(s)], axis=1), color="accent", width=1.4)
    b.point((60, quotient(AL)), color="accent", r=2)
    b.point((90, quotient(math.pi / 2)), color="accent", r=2)
