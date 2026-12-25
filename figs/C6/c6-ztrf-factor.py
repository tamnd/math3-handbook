"""C6, Chapter 5, fig:ztrf-factor. The four real filters with one squared gain, and where their energy lies.

H(z) = (1 - 0.5/z)(1 - 0.8/z + 0.64/z^2) has the zeros 0.5 and 0.8 e^(+-i pi/3). The program mirrors one zero, the
pair, or all three, checks that the squared gain stays the same, and checks the partial energies."""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

from _ltis import Ax
from _ztrf import at, ring

ZEROS = [0.5 + 0j, 0.8 * cmath.exp(1j * math.pi / 3), 0.8 * cmath.exp(-1j * math.pi / 3)]


def taps(mirrored):
    """The product of 1 - q/z, or of 1/z - conj(q) for a mirrored zero."""
    h = np.array([1.0 + 0j])
    for q, m in zip(ZEROS, mirrored):
        h = np.convolve(h, [-q.conjugate(), 1] if m else [1, -q])
    assert max(abs(h.imag)) < 1e-12
    return h.real


FILTERS = [taps(m) for m in ((0, 0, 0), (1, 0, 0), (0, 1, 1), (1, 1, 1))]
ENERGY = [np.cumsum(h**2) for h in FILTERS]


def power(h, w):
    return abs(sum(v * cmath.exp(-1j * k * w) for k, v in enumerate(h))) ** 2


assert np.allclose(FILTERS[0], [1, -1.3, 1.04, -0.32]) and np.allclose(FILTERS[3], [-0.32, 1.04, -1.3, 1])
assert all(abs(power(h, w) - power(FILTERS[0], w)) < 1e-12 for h in FILTERS for w in np.linspace(0, math.pi, 50))
assert np.allclose(ENERGY, [[1, 2.69, 3.7716, 3.874], [0.25, 2.21, 3.4644, 3.874], [0.4096, 1.664, 3.624, 3.874],
                            [0.1024, 1.184, 2.874, 3.874]])
assert all((ENERGY[0] >= e - 1e-12).all() for e in ENERGY)

ALT = ("Three plots. The first shows the unit circle with three dots inside and three small circles outside, and a "
       "line from each dot to its mirror image. The second is a positive curve from 0 to pi that is small up to "
       "about pi/3, with its lowest point near the frequency 1, and high near pi. The third shows four rising curves "
       "over the taps 0 to 3 that end at 3.874. The solid one is above the three others at the first three taps.")


@figure("c6-ztrf-factor", size=(FULL, 1.95), panels=3, aspect="equal", alt=ALT)
def factor(cs):
    a, b, c = cs
    for k in cs:
        k.view(-0.16, 1.72, -0.18, 1.62)
    ax = Ax(a, (-1.25, 2.25), (-1.75, 1.75), 1.5, 1.5, over=0.05)
    ring(ax, 1.0, color="muted", width=0.7)
    for q in ZEROS:
        m = 1 / q.conjugate()
        a.segment(at(ax, q), at(ax, m), color="muted", width=0.8)
        a.point(at(ax, m), hollow=True, r=2.2)
        a.point(at(ax, q), color="accent", r=2.4)
    a.caption = "the zeros of $G$"
    top = power(FILTERS[0], math.pi)
    assert abs(top - 3.66**2) < 1e-9
    bx = Ax(b, (0, math.pi), (0, 14), 1.4, 1.35, left=0.08, xticks=[(math.pi, r"\pi")], yticks=[(5, "5"), (10, "10")],
            xlabel=r"\omega", over=0.08)
    bx.curve([(w, power(FILTERS[0], w)) for w in np.linspace(0, math.pi, 100)], color="accent", width=1.2)
    b.caption = r"$R(\omega)$"
    dx = Ax(c, (0, 3.2), (0, 4.2), 1.4, 1.35, left=0.05, xticks=[(1, "1"), (2, "2"), (3, "3")],
            yticks=[(2, "2"), (4, "4")], xlabel="n", over=0.08)
    for e, dash in zip(ENERGY[1:], ("dashed", "dash dot", "dotted")):
        dx.curve(list(enumerate(e)), color="ink", width=0.9, dash=dash)
        for n, v in enumerate(e):
            c.point(dx(n, v), r=1.1)
    dx.curve(list(enumerate(ENERGY[0])), color="accent", width=1.2)
    for n, v in enumerate(ENERGY[0]):
        c.point(dx(n, v), color="accent", r=1.7)
    c.caption = "energy up to tap $n$"
