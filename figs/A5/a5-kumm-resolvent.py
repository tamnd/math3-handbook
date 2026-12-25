"""A5, Chapter 8, fig:kumm-resolvent. The Lagrange resolvent of theta = 2 cos(2 pi/9).

The roots of x^3 - 3x + 1 are theta = 2 cos(2 pi/9), sigma(theta) = theta^2 - 2 = 2 cos(4 pi/9) and
sigma^2(theta) = 2 cos(8 pi/9). The resolvent (omega, theta) = theta + omega sigma(theta) + omega^2 sigma^2(theta) is
drawn as three arrows head to tail; it equals 3 e^(2 pi i/9), and its cube is 27 omega. The program checks these.
"""

import cmath
import math

from mhb.figlib import figure

TH = 2 * math.cos(2 * math.pi / 9)
S1 = TH * TH - 2
S2 = S1 * S1 - 2
assert abs(S1 - 2 * math.cos(4 * math.pi / 9)) < 1e-12 and abs(S2 - 2 * math.cos(8 * math.pi / 9)) < 1e-12
assert abs(S2 * S2 - 2 - TH) < 1e-12
assert all(abs(t ** 3 - 3 * t + 1) < 1e-12 for t in (TH, S1, S2))
W = cmath.exp(2j * math.pi / 3)
TERMS = [TH, W * S1, W * W * S2]
R = sum(TERMS)
assert abs(R - 3 * cmath.exp(2j * math.pi / 9)) < 1e-12
assert abs(R ** 3 - 27 * W) < 1e-9

ALT = ("The complex plane. Three dots on the real axis mark the roots theta, about 1.53, sigma theta, about 0.35, "
       "and sigma squared theta, about minus 1.88. Three arrows head to tail start at 0: theta along the real axis, "
       "then omega times sigma theta, then omega squared times sigma squared theta. They end at the resolvent, a "
       "point at distance 3 from 0 at the angle 40 degrees, on a dashed arc of radius 3. A dashed line goes from 0 "
       "straight to it.")


@figure("a5-kumm-resolvent", size=(4.2, 2.5), alt=ALT)
def resolvent(c):
    c.axes(-2.2, 3.3, -0.4, 2.3, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=(), yticks=(),
           zero="0")
    c.arc((0, 0), 3, 0, 60, color="muted", width=0.5, dash="dashed")
    for x, nm, pos in ((TH, r"\theta", "below"), (S1, r"\sigma(\theta)", "below"),
                       (S2, r"\sigma^2(\theta)", "below")):
        c.point((x, 0), nm, pos=pos, color="ink", hollow=True, r=2.2, lcolor="ink", size="footnotesize")
    p = 0j
    names = [None, r"\omega\,\sigma(\theta)", r"\omega^2\sigma^2(\theta)"]
    sides = [None, "left", "right"]
    for t, nm, sd in zip(TERMS, names, sides):
        q = p + t
        c.arrow((p.real, p.imag), (q.real, q.imag), color="accent", width=0.8)
        if nm:
            c.label(((p.real + q.real) / 2, (p.imag + q.imag) / 2), nm, pos=sd, size="footnotesize")
        p = q
    c.arrow((0, 0), (R.real, R.imag), color="ink", width=0.4, dash="dashed")
    c.point((R.real, R.imag), r"(\omega, \theta) = 3e^{2\pi i/9}", pos="right", color="accent", r=2.4,
            lcolor="ink", size="footnotesize")
