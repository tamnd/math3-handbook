"""C6, Chapter 5, fig:ztrf-bilinear. The map z = (1 + s)/(1 - s) from the left half-plane to the unit disc.

The program checks that the lines Re s = -0.25, -0.5, -1 and Im s = 0.5, 1 go to circles, that the imaginary axis goes
to the unit circle with the frequency tan(w/2), and that the Butterworth poles of order 2 go to the poles of the
recursion that the text gives for the edge pi/2."""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.style import tint

from _ltis import Ax
from _ztrf import at, cross, disc, ring


def z(s):
    return (1 + s) / (1 - s)


POLES = [cmath.exp(0.75j * math.pi), cmath.exp(-0.75j * math.pi)]
assert all(abs(p**4 + 1) < 1e-12 for p in POLES)
assert abs(sum(z(p) for p in POLES)) < 1e-12 and abs(z(POLES[0]) * z(POLES[1]) - 0.17157) < 5e-6


def image(sigma):
    """Center and radius of the image of the line Re s = sigma: the circle has a diameter from z(sigma) to -1."""
    return (z(sigma) - 1) / 2, (z(sigma) + 1) / 2


for sig in (-0.25, -0.5, -1.0):
    m, rad = image(sig)
    assert all(abs(abs(z(complex(sig, t)) - m) - rad) < 1e-12 for t in np.linspace(-9, 9, 50))
for w in np.linspace(-3, 3, 40):
    assert abs(z(1j * math.tan(w / 2)) - cmath.exp(1j * w)) < 1e-12

ALT = ("Left, the left half-plane in gray with three dashed vertical lines, four solid horizontal rays, and crosses at "
       "the angles 135 and -135 degrees. Middle, the unit disc in gray. The vertical lines have become dashed circles "
       "that touch each other at -1, the rays are solid arcs that end at -1, and the crosses lie on the imaginary axis. Right, the "
       "curve tan(w/2) from 0 to large values near pi, with its dashed tangent at 0.")


@figure("c6-ztrf-bilinear", size=(FULL, 1.95), panels=3, aspect="equal", alt=ALT)
def bilinear(cs):
    a, b, c = cs
    for k in cs:
        k.view(-0.12, 1.75, -0.18, 1.66)
    ax = Ax(a, (-2, 0.6), (-1.5, 1.5), 1.3, 1.5, left=0.08, over=0.07, xlabel="", ylabel="")
    a.path([ax(-2, -1.5), ax(0, -1.5), ax(0, 1.5), ax(-2, 1.5)], closed=True, color=None, fill=tint("muted", 0.8), layer=0)
    for sig in (-0.25, -0.5, -1.0):
        ax.curve([(sig, -1.5), (sig, 1.5)], color="accent", dash="dashed", width=0.9)
    for t in (-1.0, -0.5, 0.5, 1.0):
        ax.curve([(-2, t), (0, t)], color="ink", width=0.7)
    for p in POLES:
        cross(a, at(ax, p), s=0.045, width=1.2)
    a.label(ax(0, 1), "i", pos="right", size="scriptsize")
    a.label(ax(-1, 0), "-1", pos="below left", size="scriptsize")
    a.caption = "the plane of $s$"
    bx = Ax(b, (-1.2, 1.2), (-1.2, 1.2), 1.5, 1.5, left=0.05, over=0.07)
    disc(bx, 1.0, gray=0.8)
    ring(bx, 1.0, color="muted", width=0.8)
    for sig in (-0.25, -0.5, -1.0):
        m, rad = image(sig)
        ring(bx, rad, center=complex(m, 0), color="accent", width=0.9, dash="dashed")
    for t in (-1.0, -0.5, 0.5, 1.0):
        pts = [z(complex(-math.tan(u), t)) for u in np.linspace(0, math.pi / 2 - 1e-4, 60)]
        bx.curve([(p.real, p.imag) for p in pts], color="ink", width=0.7)
    for p in POLES:
        cross(b, at(bx, z(p)), s=0.045, width=1.2)
    b.label(bx(1, 0), "1", pos="below right", size="scriptsize")
    b.label(bx(-1, 0), "-1", pos="below left", size="scriptsize", gap=1)
    b.caption = "the plane of $z$"
    dx = Ax(c, (0, math.pi), (0, 4), 1.35, 1.35, left=0.1, xticks=[(math.pi / 2, r"\frac{\pi}{2}"), (math.pi, r"\pi")],
            yticks=[(1, "1"), (3, "3")], xlabel=r"\omega", ylabel=r"\Omega", over=0.08)
    dx.curve([(0, 0), (math.pi, math.pi / 2)], color="ink", width=0.9, dash="dashed")
    dx.curve([(w, math.tan(w / 2)) for w in np.linspace(0, 2 * math.atan(4), 90)], color="accent", width=1.2)
    c.caption = "the frequencies"
