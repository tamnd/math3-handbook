"""N15, Chapter 4, fig:plsh-ellipsoid. The domain |z|^2 + |w|^4 < 1 and its Levi form at unit tangent vectors.

The program compares the formula 4x / (1 - x^2 + 4x^3) with the Levi form at normalized complex tangent vectors, and
finds the maximum.
"""

import numpy as np

from mhb.figlib import WIDE, figure

X = np.linspace(0, 1, 2001)


def f(x):
    return 4 * x / (1 - x ** 2 + 4 * x ** 3)


z, w = np.sqrt(1 - X ** 2), np.sqrt(X)
s, t = -2 * w ** 3, z
assert np.allclose(z * s + 2 * w ** 3 * t, 0)
assert np.allclose((s ** 2 + 4 * w ** 2 * t ** 2) / (s ** 2 + t ** 2), f(X))
K = int(np.argmax(f(X)))
assert np.isclose(X[K], 0.545, atol=1e-3) and np.isclose(f(X[K]), 1.614, atol=1e-3) and np.isclose(f(1.0), 1)

ALT = ("Two charts. Left: with the axes |z| and |w| a region is filled, bounded by the axes and a curve from (0, 1) to "
       "(1, 0). A hollow dot marks the point (1, 0). Right: a curve over x from 0 to 1 starts at 0, rises to a marked "
       "maximum of 1.61 near x = 0.545 and falls to 1 at x = 1.")


@figure("n15-plsh-ellipsoid", size=(WIDE, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def ellipsoid(a, b):
    q = np.linspace(0, np.pi / 2, 81)
    edge = np.column_stack([np.cos(q), np.sqrt(np.sin(q))])
    a.view(-0.17, 1.36, -0.2, 1.28)
    a.region([(0, 0), *map(tuple, edge)], k=0.84)
    a.axes(0, 1.12, 0, 1.08, xlabel=r"\lvert z \rvert", ylabel=r"\lvert w \rvert", xticks=(1,), yticks=(1,), zero="0",
           over=0.06)
    a.path(edge, color="accent", width=1.3)
    a.point((1, 0), hollow=True, r=2.4)
    b.view(-0.2, 1.36, -0.32, 2.05)
    b.axes(0, 1.12, 0, 1.75, xlabel="x", ylabel="", xticks=(1,), yticks=(1,), zero="0", over=0.08)
    b.path(np.column_stack([X[::20], f(X[::20])]), color="accent", width=1.3)
    b.path([(X[K], 0), (X[K], f(X[K]))], color="muted", width=0.5, dash="dashed")
    b.label((X[K], 0), "0.545", pos="below", size="footnotesize")
    b.point((X[K], f(X[K])), r=1.8)
    b.label((X[K], f(X[K])), "1.614", pos="above", size="footnotesize")
    b.point((1, 1), r=1.6)
    a.caption, b.caption = "the domain", "the Levi form"
