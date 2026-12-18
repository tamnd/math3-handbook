"""C3, Chapter 1, fig:cond-ellipse. What a matrix does to the unit ball of the 2-norm and of the inf-norm.

A = [1 0.5; 0.25 1]. Panel (a): A maps the unit circle to an ellipse whose largest semi-axis is sigma_1 = ||A||_2;
the circle of that radius touches the ellipse. Panel (b): A maps the square |x|_inf <= 1 to a parallelogram; its
corner A(1, 1) = (1.5, 1.25) lies on the square of half-side ||A||_inf = 1.5. The program checks the two norms
with numpy: ||A||_2 = 1.3828 (to four digits) and ||A||_inf = 1.5."""

import math

import numpy as np

from mhb.figlib import FULL, figure

A = np.array([[1.0, 0.5], [0.25, 1.0]])
U, S, VT = np.linalg.svd(A)
S1 = float(S[0])
NI = float(np.abs(A).sum(axis=1).max())
assert abs(S1 - 1.3828) < 5e-5 and NI == 1.5, (S1, NI)
assert np.allclose(A @ [1, 1], [1.5, 1.25])
T = np.linspace(0, 2 * math.pi, 241)
CIRCLE = np.stack([np.cos(T), np.sin(T)], axis=1)
ELLIPSE = CIRCLE @ A.T
SQUARE = np.array([[1, 1], [-1, 1], [-1, -1], [1, -1]], float)
PARA = SQUARE @ A.T
V1 = U[:, 0] * S1 * np.sign(U[0, 0])

ALT = ("Two panels. In (a) a grey unit circle, its image under A, a tilted accent ellipse, and a dashed circle of "
       "radius sigma 1 = 1.38 that touches the ellipse at the ends of its long axis; an arrow marks the long "
       "semi-axis. In (b) a grey unit square, its image, an accent parallelogram, and a dashed square of half-side "
       "1.5 that the corner (1.5, 1.25) of the parallelogram touches.")


@figure("c3-cond-ellipse", size=(FULL * 0.85, 2.3), panels=2, alt=ALT)
def ellipse(a, b):
    for c in (a, b):
        c.axes(-1.7, 1.7, -1.7, 1.7, xlabel="", ylabel="", xticks=[-1, 1], yticks=[-1, 1], over=0.15,
               xticklabels=["", ""], yticklabels=["", ""])
        # The tick labels sit in the corners that no curve crosses.
        for p, t, pos in (((1, 0), "1", "below right"), ((-1, 0), "-1", "above left"),
                          ((0, 1), "1", "above left"), ((0, -1), "-1", "below right")):
            c.label(p, t, pos=pos, size="footnotesize", gap=2.6)
    a.curve(CIRCLE, color="muted", width=0.6)
    a.curve(ELLIPSE, color="accent")
    a.circle((0, 0), S1, color="ink", width=0.5, dash="dashed")
    a.arrow((0, 0), V1, color="ink", width=0.7, label=r"\sigma_1", pos="above left", at=0.6)
    a.caption = r"$\|A\|_2 = \sigma_1$"
    b.polygon(SQUARE, color="muted", width=0.6)
    b.polygon(PARA, color="accent", width=1.2)
    b.polygon(NI * SQUARE, color="ink", width=0.5, dash="dashed")
    b.point(PARA[0], label="A(1, 1)", pos="right", size="footnotesize")
    b.caption = r"$\|A\|_\infty = 1.5$"
