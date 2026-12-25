"""G8, Chapter 2, fig:lcc-latitude.

Transport around the circles at phi = 30, 60 and 90 degrees from the north pole of the unit sphere. The vector starts at
the front point theta = 0 and points north, and it goes east. The thin arrows are the vector at twelve points, and the
thick arrow is the vector when it is back.

The program solves the equation of transport and checks the angle 2 pi (1 - cos phi) against it: 48.2 degrees, 180
degrees and 360 degrees, which is the same as 0. The angle is counterclockwise seen from outside.
"""

import math

import numpy as np

from g8lcckit import Scene, grid, north, sphere, transport, turn
from mhb.figlib import FULL, figure

n = 2400
DATA = []
for deg, want in ((30, 48.2309), (60, 180.0), (90, 0.0)):
    phi = math.radians(deg)
    S = transport(lambda t: sphere(phi, t), north(phi, 0), 0, 2 * math.pi, n)
    a = math.degrees(turn(S[0], S[-1], sphere(phi, 0))) % 360
    assert abs((a - want + 180) % 360 - 180) < 1e-3, (deg, a)
    assert abs(((360 * (1 - math.cos(phi))) - want + 180) % 360 - 180) < 1e-3
    DATA.append((phi, S))
ALT = ("Three spheres, each with one circle of latitude, at 30, 60 and 90 degrees from the north pole. Thin arrows show "
       "a vector that is carried around the circle from the front point. The thick arrow at the front point is the "
       "vector after one round. It is turned to the left by 48.2 degrees, points south, and points north again.")


def scene(ax, phi, S):
    s = Scene(ax)
    s.surface(grid(sphere, 0, math.pi, 0, 2 * math.pi, 18, 36), color="light", width=0.05, k=(0.45, 0.9), opacity=0.75)
    s.curve([sphere(phi, t) for t in np.linspace(0, 2 * math.pi, 121)], color="ink", width=0.6)
    s.draw()
    ks = sorted(range(12), key=lambda k: s.depth(sphere(phi, k * math.pi / 6)))
    for k in ks:
        p = sphere(phi, k * math.pi / 6)
        ax.arrow(p, p + 0.4 * S[k * n // 12], color="ink" if k == 0 else "muted", width=0.7)
    p = sphere(phi, 0)
    ax.arrow(p, p + 0.4 * S[-1], color="accent", width=1.6)
    ax.point(p, r=1.3)


@figure("g8-lcc-latitude", size=(FULL, 2.1), panels=3, view=(0, 35), alt=ALT)
def latitude(a, b, c):
    for ax, (phi, S), deg in zip((a, b, c), DATA, (30, 60, 90)):
        scene(ax, phi, S)
        ax.caption = rf"$\varphi = {deg}^\circ$"
