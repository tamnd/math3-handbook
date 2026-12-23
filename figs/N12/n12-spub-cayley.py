"""N12, Chapter 4, fig:spub-cayley. The Cayley map phi(t) = (t - i)/(t + i).

(a) The real line from -2 to 5, with the spectrum [0, infinity) of -d^2/dx^2 in bold and the points -1, 0, 1, 3.
(b) The unit circle, with the image of [0, infinity), the lower half circle from -1 to 1, in bold, and the images
phi(-1) = i, phi(0) = -1, phi(1) = -i, phi(3) = (4 - 3i)/5. The point 1, the image of plus and minus infinity, is
hollow. The program checks these values, that |phi(t)| = 1, and that phi maps t > 0 into the lower half plane.
"""

import numpy as np

from mhb.figlib import FULL, figure


def phi(t):
    return (t - 1j) / (t + 1j)


PTS = [-1.0, 0.0, 1.0, 3.0]
IMG = [phi(t) for t in PTS]
assert abs(IMG[0] - 1j) < 1e-12 and abs(IMG[1] + 1) < 1e-12 and abs(IMG[2] + 1j) < 1e-12
assert abs(IMG[3] - (0.8 - 0.6j)) < 1e-12
TT = np.concatenate([np.linspace(0, 10, 400), np.geomspace(10, 1e6, 200)])
ARC = phi(TT)
assert np.all(np.abs(np.abs(ARC) - 1) < 1e-12) and np.all(ARC.imag[1:] < 0)
assert abs(ARC[-1] - 1) < 1e-5

ALT = ("Two panels. Left: a horizontal real line from -2 to 5 with the half-line from 0 to the right drawn thick, and "
       "dots at -1, 0, 1 and 3. Right: the unit circle; its lower half from -1 through -i to 1 is drawn thick, and "
       "dots mark i, -1, -i and 0.8 - 0.6i, the images of -1, 0, 1 and 3. The point 1 on the right of the circle is "
       "an open circle.")


@figure("n12-spub-cayley", size=(FULL, 1.9), panels=2, aspect="equal", share=False, ratios=(1.5, 1), alt=ALT)
def cayley(a, b):
    a.view(-2.4, 5.6, -1.2, 1.2)
    a.path([(-2.3, 0), (5.5, 0)], color="ink", width=0.5, arrow="->")
    a.path([(0, 0), (5.3, 0)], color="accent", width=2.2)
    a.label((5.5, 0), "t", pos="above", size="footnotesize")
    names = ["-1", "0", "1", "3"]
    for t, n in zip(PTS, names):
        a.point((t, 0), color="accent" if t >= 0 else "ink", r=1.8)
        a.label((t, 0), n, pos="below", size="footnotesize", gap=3)
    a.text((2.6, 0.45), "spectrum", size="scriptsize", color="accent")
    b.view(-1.6, 1.6, -1.45, 1.45)
    b.path([(-1.4, 0), (1.4, 0)], color="light", width=0.4)
    b.path([(0, -1.3), (0, 1.3)], color="light", width=0.4)
    b.circle((0, 0), 1, color="muted", width=0.6)
    b.curve([(z.real, z.imag) for z in ARC], color="accent", width=2.2)
    labels = ["i", "-1", "-i", r"\varphi(3)"]
    where = ["above right", "left", "below", "below right"]
    for z, n, w in zip(IMG, labels, where):
        b.point((z.real, z.imag), n, pos=w, color="ink", r=1.8, size="footnotesize")
    b.point((1, 0), "1", pos="right", color="accent", hollow=True, r=2.0, size="footnotesize")
    a.caption = r"$t \in \mathbb{R}$"
    b.caption = r"$\varphi(t)$ on the unit circle"
