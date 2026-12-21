"""N7, Chapter 8, fig:sptr-shift-parts. The parts of the spectra of the right shift S and the left shift S* on l^2.

For S the open disc is residual spectrum and the circle is continuous spectrum; for S* the open disc is point
spectrum and the circle is continuous spectrum. The program checks the facts behind the picture on long finite
sections: for |z| < 1 the vector (1, z, z^2, ...) is an eigenvector of S*, the same vector is orthogonal to the range
of z - S (the conjugate of z in place of z), and ||(z - S) x|| >= (1 - |z|) ||x|| on random vectors.
"""

import cmath

import numpy as np

from mhb.figlib import FULL, figure

K = 400
rng = np.random.default_rng(8)


def right(x):
    return np.concatenate([[0], x[:-1]])


def left(x):
    return np.concatenate([x[1:], [0]])


for z in (0.5, 0.3 + 0.6j, -0.8j):
    v = z ** np.arange(K)
    assert np.linalg.norm(left(v)[:-1] - z * v[:-1]) < 1e-12
    b = np.conj(z) ** np.arange(K)
    for _ in range(5):
        x = rng.normal(size=K) + 1j * rng.normal(size=K)
        x[-1] = 0
        y = z * x - right(x)
        assert abs(np.vdot(b, y)) < 1e-9 * np.linalg.norm(x)
        assert np.linalg.norm(y) >= (1 - abs(z)) * np.linalg.norm(x) - 1e-9
for t in np.linspace(0, 2 * np.pi, 7):
    z = cmath.exp(1j * t)
    assert np.linalg.norm(left(z ** np.arange(K))) > 10

ALT = ("Two panels, each the closed unit disc in the complex plane. Left, for the right shift S: the open disc is "
       "shaded and marked residual, and the unit circle is drawn thick and marked continuous. Right, for the left "
       "shift S*: the open disc is shaded and marked point, and the unit circle is again thick and marked continuous.")


def panel(c, inside, title):
    c.view(-1.35, 1.35, -1.3, 1.3)
    a = np.linspace(0, 2 * np.pi, 145)
    c.region(np.stack([0.985 * np.cos(a), 0.985 * np.sin(a)], axis=1), color="accent")
    c.segment((-1.3, 0), (1.3, 0), color="muted", width=0.4)
    c.segment((0, -1.25), (0, 1.25), color="muted", width=0.4)
    c.circle((0, 0), 1, color="accent", width=1.6)
    c.text((-0.42, 0.42), inside, size="scriptsize")
    c.label((0.8, -0.8), r"\sigma_c", pos="below right", size="scriptsize", color="accent", gap=2)
    c.label((1, 0), "1", pos="below right", size="scriptsize", gap=1.5)
    c.caption = title


@figure("n7-sptr-shift-parts", size=(FULL * 0.8, 2.0), panels=2, aspect="equal", alt=ALT)
def shift_parts(a, b):
    panel(a, r"$\sigma_r$", "$S$")
    panel(b, r"$\sigma_p$", "$S^*$")
