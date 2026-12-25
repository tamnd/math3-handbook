"""G6, Chapter 4, fig:hodg-three-spaces. The splitting of the square integrable 1-forms into three orthogonal spaces.

The three spaces E, E* and H are drawn as three orthogonal axes in an oblique view. The form omega is the vector
(1.3, 0.8, 1.0) with the projections e, e* and h. The plane of E and H, which holds the closed forms, is shaded. The
program checks that the projections add up to omega and that the squares of their lengths add up.
"""

import numpy as np

from mhb.figlib import FULL, figure

OM = np.array([1.3, 0.8, 1.0])                  # components in E, E*, H
E, S, HH = (np.eye(3)[k] * OM[k] for k in range(3))
assert np.allclose(E + S + HH, OM) and abs(OM @ OM - (E @ E + S @ S + HH @ HH)) < 1e-12


def pr(p):
    """The oblique view: E to the right, H upwards, E* towards the lower left."""
    return (p[0] - 0.62 * p[1], p[2] - 0.5 * p[1])


ALT = ("Three axes from one point 0: E to the right, the space of harmonic forms upwards, and E star towards the "
       "lower left. The plane of E and the harmonic forms is shaded and labelled d omega = 0, the closed forms. A "
       "vector omega ends at the corner of a dashed box whose edges on the axes end at e, e star and h.")


@figure("g6-hodg-three-spaces", size=(FULL * 0.62, 2.3), alt=ALT)
def plot(ax):
    ax.region([pr(p) for p in ((0, 0, 0), (1.85, 0, 0), (1.85, 0, 1.4), (0, 0, 1.4))], color="series1", k=0.9)
    for end, name, pos in (((2.1, 0, 0), "E", "right"), ((0, 1.5, 0), r"E^\star", "below left"),
                           ((0, 0, 1.6), r"\mathcal{H}(X)", "above")):
        ax.arrow(pr((0, 0, 0)), pr(end), color="ink", width=0.7)
        ax.label(pr(end), name, pos=pos, size="footnotesize")
    e, s, h = OM
    for p, q in (((e, 0, 0), (e, s, 0)), ((0, s, 0), (e, s, 0)), ((e, s, 0), (e, s, h)), ((0, s, h), (e, s, h)),
                 ((0, 0, h), (0, s, h)), ((0, s, 0), (0, s, h)), ((e, 0, h), (e, s, h)), ((e, 0, 0), (e, 0, h)),
                 ((0, 0, h), (e, 0, h))):
        ax.segment(pr(p), pr(q), color="muted", width=0.5, dash="dashed")
    ax.arrow(pr((0, 0, 0)), pr(OM), color="series2", width=1.2)
    ax.label(pr(OM), r"\omega", pos="right", size="footnotesize", color="series2")
    for p, name, pos in (((e, 0, 0), "e", "below right"), ((0, s, 0), r"e^\star", "above left"), ((0, 0, h), "h", "above left")):
        ax.point(pr(p), r=1.6)
        ax.label(pr(p), name, pos=pos, size="footnotesize")
    ax.label(pr((1.83, 0, 1.38)), r"d\omega = 0", pos="below left", size="footnotesize", color="series1")
