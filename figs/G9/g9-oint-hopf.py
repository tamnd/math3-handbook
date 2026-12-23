"""G9, Chapter 4, fig:oint-hopf. Zeros that move into one ball and cancel there.

(a) Four zeros with two signs + and two signs - and paths into one small disc. (b) The map f(z) = (z - a) conj(z - b) on the
disc, with a zero of sign + at a and one of sign - at b. (c) A map g without a zero that agrees with f on the circle. Its
argument is the harmonic extension of the argument of f, and its size is interpolated between the size of f on the circle
and 0.7. The program checks that the winding number of f on the circle is 0, that g = f there and that g has no zero.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

TAU = 2 * math.pi
PA, PB = complex(-0.42, 0.08), complex(0.42, -0.08)
N = 512


def f(z):
    return (z - PA) * (z - PB).conjugate()


TH = TAU * np.arange(N) / N
RIM = np.array([f(cmath.exp(1j * t)) for t in TH])
STEP = np.angle(np.roll(RIM, -1) / RIM)
assert np.allclose(STEP.sum(), 0)                            # the winding number on the circle is 0
ARG = np.angle(RIM[0]) + np.concatenate([[0], np.cumsum(STEP)[:-1]])
COEF = np.fft.fft(ARG) / N


def g(z):
    r, t = abs(z), cmath.phase(z)
    arg = COEF[0].real + sum(2 * (COEF[n] * r ** n * cmath.exp(1j * n * t)).real for n in range(1, 40))
    size = abs(f(cmath.exp(1j * t)))
    return (r * size + (1 - r) * 0.7) * cmath.exp(1j * arg)


for t in TH[::16]:
    z = cmath.exp(1j * t)
    assert np.allclose(g(z), f(z), atol=1e-6)
GRID = [complex(x, y) for x in np.linspace(-1, 1, 41) for y in np.linspace(-1, 1, 41) if x * x + y * y <= 1]
assert min(abs(g(z)) for z in GRID) > 0.3
SMALL = 0.02
for p, want in ((PA, 1), (PB, -1)):
    w = [f(p + SMALL * cmath.exp(1j * t)) for t in np.linspace(0, TAU, 65)]
    assert np.allclose(sum(cmath.phase(v / u) for u, v in zip(w, w[1:])) / TAU, want)

BLOB = [((1 + 0.10 * math.cos(3 * t + 0.6)) * 1.18 * math.cos(t), (1 + 0.10 * math.cos(3 * t + 0.6)) * 0.98 * math.sin(t))
        for t in np.linspace(0, TAU, 121)]
BALL = (np.array([0.12, -0.02]), 0.27)
ZEROS = [((-0.78, 0.36), 1), ((-0.55, -0.55), -1), ((0.50, 0.40), 1), ((0.80, -0.38), -1)]

ALT = ("Three panels. On the left, a region with four marked points, two with the sign plus and two with the sign minus, and "
       "arrows from them into a small disc B. In the middle, the disc with small arrows of a plane field that has one zero with "
       "the sign plus and one with the sign minus. On the right, the same arrows on the circle, and inside a field with no "
       "zero.")


@figure("g9-oint-hopf", size=(FULL, 1.9), panels=3, share=False, alt=ALT)
def hopf(a, b, c):
    a.view(-1.45, 1.45, -1.25, 1.25)
    a.region(BLOB, color="series1", k=0.88, edge="series1", width=1.0)
    a.circle(BALL[0], BALL[1], color="series2", width=1.3)
    a.label(BALL[0], "B", pos="center", color="series2")
    for (x, y), s in ZEROS:
        p = np.array([x, y])
        d = (BALL[0] - p) / np.linalg.norm(BALL[0] - p)
        a.arrow(p + 0.09 * d, BALL[0] - (BALL[1] + 0.03) * d, color="muted", width=0.9)
        a.point(p, color="ink", r=2.0)
        a.label(p, "+" if s > 0 else "-", pos="above" if y > 0 else "below", gap=4)
    for ax, field in ((b, f), (c, g)):
        ax.view(-1.45, 1.45, -1.25, 1.25)
        ax.circle((0, 0), 1.0, color="series2", width=1.3)
        for r, n in ((1.0, 16), (0.70, 11), (0.38, 6)):
            for k in range(n):
                z = r * cmath.exp(1j * TAU * (k + (0.5 if r < 1 else 0)) / n)
                if ax is b and min(abs(z - PA - 0.2j), abs(z - PB - 0.2j)) < 0.2:
                    continue            # the place of a sign
                w = field(z)
                w = 0.23 * w / abs(w) * min(1.0, 0.55 + 0.45 * abs(w))
                if r < 1:
                    z = z - w / 2
                ax.arrow((z.real, z.imag), ((z + w).real, (z + w).imag), color="ink" if r == 1.0 else "series1", width=0.8)
    for p, s in ((PA, "+"), (PB, "-")):
        b.point((p.real, p.imag), color="ink", r=2.0)
        b.label((p.real, p.imag), s, pos="above", gap=4)
