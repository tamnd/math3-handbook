"""G6, Chapter 9, fig:unfm-perron. Perron's method for the disc |z| < 1 without D = {|z| <= 1/5}, on the real axis.

The dashed curves are v(z) = max(0, 1 - log(|z|/r)/log(R/r)) for |z| < R and 0 elsewhere, with r = 1/5 and R = 0.35, 0.5, 0.7.
The solid curve is the envelope -log|z|/log 5. The program checks that the members lie below the envelope and increase
with R, and that the envelope is 1 on |z| = 1/5 and 0 on |z| = 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

r = 0.2
RS = [0.35, 0.5, 0.7]


def member(x, R):
    x = abs(x)
    return max(0.0, 1 - math.log(x / r) / math.log(R / r)) if x < R else 0.0


def omega(x):
    return -math.log(abs(x)) / math.log(5)


XS = np.linspace(r, 1, 161)
for x in XS:
    vals = [member(x, R) for R in RS] + [omega(x)]
    assert all(p <= q + 1e-12 for p, q in zip(vals, vals[1:]))
assert abs(omega(r) - 1) < 1e-12 and omega(1) == 0 and all(abs(member(r, R) - 1) < 1e-12 for R in RS)

ALT = ("Graphs over the interval from -1 to 1, symmetric about 0. Over the short middle interval D stands a grey "
       "band of the height 1. On both sides four curves start at height 1 at the ends of D and fall. Three dashed "
       "ones reach 0 at the distances 0.35, 0.5 and 0.7 from 0. The solid one lies above them and reaches 0 at the "
       "distance 1.")


@figure("g6-unfm-perron", size=(FULL * 0.85, 1.95), aspect="auto", alt=ALT)
def plot(c):
    c.region([(-r, 0), (r, 0), (r, 1), (-r, 1)], color="muted", k=0.85)
    c.axes(-1, 1, 0, 1, xlabel="x", ylabel="", xticks=[-1, 1] + [s * R for R in RS for s in (-1, 1)], yticks=[], over=0.09)
    c.label((0.1, 0.5), "D", pos="center", size="footnotesize")
    for s in (-1, 1):
        for R in RS:
            q = [(s * x, member(x, R)) for x in np.linspace(r, R, 60)] + [(s * 1.0, 0.0)]
            c.path(q[:-1], color="series2", width=0.9, dash="dashed")
        c.curve([(s * x, omega(x)) for x in XS], color="series1")
        c.segment((s * r, 0), (s * r, 1), color="muted", width=0.5)
    c.label((0.6, omega(0.6)), r"\omega_\Omega", pos="above right", size="footnotesize", color="series1")
    c.label((0.2, 1), "1", pos="above", size="footnotesize")
    c.label((-0.2, 1), "1", pos="above", size="footnotesize")
