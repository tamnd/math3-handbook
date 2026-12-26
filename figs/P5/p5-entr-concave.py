"""P5, Chapter 1, fig:entr-concave. The entropy of a mixture of two laws between its two bounds.

For p = (0.8, 0.2, 0) and q = (0, 0.1, 0.9) the program computes the entropy of t p + (1 - t) q, the chord
t H(p) + (1 - t) H(q), and the chord plus h(t). It checks both bounds on a grid, and the values 0.595, 1.458 and 1.595
for t = 1/2.
"""

import numpy as np

from mhb.figlib import FULL, figure

P, Q = np.array([0.8, 0.2, 0]), np.array([0, 0.1, 0.9])


def H(p):
    q = np.asarray(p, float)
    q = q[q > 0]
    return float(-(q * np.log2(q)).sum())


def chord(t):
    return t * H(P) + (1 - t) * H(Q)


def mixed(t):
    return H(t * P + (1 - t) * Q)


def upper(t):
    return chord(t) + H([t, 1 - t])


T = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, 161))
assert all(chord(t) <= mixed(t) + 1e-12 and mixed(t) <= upper(t) + 1e-12 for t in T)
assert np.allclose([chord(0.5), mixed(0.5), upper(0.5)], [0.595, 1.458, 1.595], atol=5e-4)

ALT = ("Three curves over the interval from 0 to 1. The lowest one is a dashed line from 0.469 to 0.722. The other two "
       "are arches with the same ends: the dashed upper bound, and the solid entropy of the mixture a little below "
       "it. At 1/2 they have dots at 0.595, 1.595 and 1.458.")


@figure("p5-entr-concave", size=(0.9 * FULL, 2.8), aspect="auto", alt=ALT)
def concave(c):
    c.axes(0, 1, 0, 1.75, xlabel=r"\lambda", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1, 1.5],
           xticklabels=[r"\tfrac12", "1"], yticklabels=["0.5", "1", "1.5"], over=0.06)
    c.region([(t, chord(t)) for t in (0, 1)] + [(t, upper(t)) for t in T[::-1]], k=0.92)
    c.helper((0.5, 0), (0.5, upper(0.5)))
    c.curve([(t, upper(t)) for t in T], color="ink", width=0.9, dash="dashed")
    c.curve([(t, chord(t)) for t in (0, 1)], color="ink", width=0.9, dash="dashed")
    c.curve([(t, mixed(t)) for t in T])
    c.point((0.5, upper(0.5)), "1.595", pos="above")
    c.point((0.5, mixed(0.5)), "1.458", pos="below left", color="accent", lcolor="ink", gap=5)
    c.point((0.5, chord(0.5)), "0.595", pos="below right", gap=5)
    c.label((0.76, 1.02), r"H(\lambda p + (1 - \lambda) q)", pos="center")
    c.segment((0.8, 1.12), (0.82, mixed(0.82) - 0.02), color="muted", width=0.4)
    c.label((0.25, 0.4), r"\lambda H(p) + (1 - \lambda) H(q)", pos="center")
    c.label((0.86, 1.7), r"\lambda H(p) + (1 - \lambda) H(q) + h(\lambda)", pos="center")
