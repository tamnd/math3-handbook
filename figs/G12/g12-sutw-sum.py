"""G12, Chapter 6, fig:sutw-sum.

The function |z| on the sphere and its partial sums up to the degrees 0, 2 and 4, as tones on the sphere and as graphs
of the height z.

The program computes the coefficients of the Legendre polynomials by integration, compares them with the functions of
the text, and checks the mean square error 1/768.
"""

import numpy as np

from _sutw import Eye, loops, share
from mhb.figlib import FULL, figure, tint

LEG = [lambda z: 1 + 0 * z, lambda z: (3 * z**2 - 1) / 2, lambda z: (35 * z**4 - 30 * z**2 + 3) / 8]
X, W = np.polynomial.legendre.leggauss(20)
X, W = (X + 1) / 2, W / 2                        # exact on [0, 1] up to the degree 39
PARTS = []
for i, p in enumerate(LEG):
    a = (4 * i + 1) * np.sum(W * X * p(X))
    assert abs(a - (1 / 2, 5 / 8, -3 / 16)[i]) < 1e-12
    PARTS.append(lambda z, a=a, p=p: a * p(z))
SUMS = [np.abs] + [lambda z, n=n: sum(p(z) for p in PARTS[:n]) for n in (1, 2, 3)]
assert abs(np.sum(W * (X - SUMS[3](X)) ** 2) - 1 / 768) < 1e-12
Z = np.linspace(-1, 1, 201)
TOP = max(f(Z).max() for f in SUMS)
assert min(f(Z).min() for f in SUMS) >= 0 and abs(TOP - 9 / 8) < 1e-12
ALT = ("Four spheres. The first is light at the equator and dark at the poles, the second has one tone, and the third and "
       "the fourth come nearer to the first. Four graphs below them compare the sums with the dashed graph of the "
       "absolute value.")
DX, H, BASE = 2.75, 1.0, -2.9


@figure("g12-sutw-sum", size=(FULL, 2.6), alt=ALT)
def picture(c):
    eye = Eye(30, 18)
    names = ("|z|", "f_0", "f_0 + f_2", "f_0 + f_2 + f_4")
    cuts = np.linspace(-1, 1, 33)
    for i, (f, name) in enumerate(zip(SUMS, names)):
        o = np.array([i * DX, 0.0])
        tone = lambda z: tint("accent", 0.97 - 0.85 * float(f(z)) / TOP)
        if i == 1:
            c.circle(o, 1, color=None, fill=tone(0.0), layer=1)
        else:
            for a, b in zip(cuts, cuts[1:]):
                if a == -1:
                    c.circle(o, 1, color=None, fill=tone((a + b) / 2), layer=1)
                    continue
                ls = loops(lambda v: v[2] - a, eye, 28)
                assert len(ls) <= 1
                for p in ls:
                    c.path(o + p, closed=True, color=None, fill=tone((a + b) / 2), layer=1)
        c.circle(o, 1, color="ink", width=0.8)
        c.label((o[0], 1), name, pos="above", gap=3)
        c.path([(o[0] - 1.08, BASE), (o[0] + 1.22, BASE)], color="ink", width=0.5, arrow="->", layer=1.5)
        c.path([(o[0], BASE), (o[0], BASE + 1.32)], color="ink", width=0.5, arrow="->", layer=1.5)
        c.label((o[0] + 1.22, BASE), "z", pos="right", gap=1, size="footnotesize")
        for z in (-1, 1):
            c.tick((o[0] + z, BASE), (0, 1))
            c.label((o[0] + z, BASE), str(z), pos="below", gap=2.6, size="footnotesize")
        c.path([(o[0] - 1, BASE + H), (o[0], BASE), (o[0] + 1, BASE + H)], color="ink", width=0.8, dash="dashed")
        if i:
            c.curve([(o[0] + z, BASE + H * f(z)) for z in Z[::4]], width=1.1)
