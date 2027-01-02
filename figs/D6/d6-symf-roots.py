"""D6, Chapter 2, fig:symf-roots. The roots of x^3 - x - 1, the powers of the complex roots, and the power sums.

The program finds the roots with numpy, checks that a + b + c = 0, ab + ac + bc = -1 and abc = 1, that |b| = |c| =
a^(-1/2), and that a^k + b^k + c^k is the integer p_k of the recursion p_k = p_(k-2) + p_(k-3) for k = 1, ..., 10.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

ROOTS = np.roots([1, 0, -1, -1])
A = float(ROOTS[np.argmin(abs(ROOTS.imag))].real)
B = complex(ROOTS[np.argmax(ROOTS.imag)])
C = B.conjugate()
assert abs(A + B + C) < 1e-12 and abs(A * B + A * C + B * C + 1) < 1e-12 and abs(A * B * C - 1) < 1e-12
assert abs(abs(B) - A ** -0.5) < 1e-12
P = [3, 0, 2]
for k in range(3, 11):
    P.append(P[k - 2] + P[k - 3])
assert P[1:] == [0, 2, 3, 2, 5, 5, 7, 10, 12, 17]
for k in range(1, 11):
    s = A ** k + B ** k + C ** k
    assert abs(s.imag) < 1e-9 and abs(s.real - P[k]) < 1e-9
    assert abs(P[k] - A ** k) <= 2 * abs(B) ** k + 1e-12

X0, W, S = 2.35, 0.27, 0.105        # the start of the right panel, the step in k, the vertical scale

ALT = ("Two panels. Left: the complex plane with the unit circle. The real root a, about 1.32, lies on the real axis. "
       "The roots b and c lie left of the imaginary axis, above and below the real axis. Two chains of straight "
       "segments start at b and c, turn around 0 and come closer to it: they join the powers of b and of c up to the tenth. Right: for k from 1 to 10, a dot "
       "at the integer p_k and a bar up to a to the power k. The dots are 0, 2, 3, 2, 5, 5, 7, 10, 12, 17, and from "
       "k = 5 on they lie close to the tops of the bars.")


@figure("d6-symf-roots", size=(FULL, 2.4), alt=ALT)
def roots(c):
    c.segment((-1.15, 0), (1.55, 0), color="muted", width=style.AXIS)
    c.segment((0, -1.05), (0, 1.05), color="muted", width=style.AXIS)
    c.circle((0, 0), 1.0, color="muted", width=style.CONSTR, dash="dashed")
    for z in (B, C):
        pts = [(float((z ** k).real), float((z ** k).imag)) for k in range(1, 11)]
        c.polyline(pts, color="muted", width=style.CONSTR)
        for p in pts[1:]:
            c.point(p, r=1.0)
    c.point((A, 0), label="a", pos="above", color="accent")
    c.point((B.real, B.imag), label="b", pos="above right", color="accent")
    c.point((C.real, C.imag), label="c", pos="below right", color="accent")
    c.label((1.0, 0), "1", pos="below right", size="small", color="muted")
    c.segment((X0, 0), (X0 + 10.6 * W, 0), color="muted", width=style.AXIS)
    c.segment((X0, 0), (X0, 18 * S), color="muted", width=style.AXIS)
    for v in (0, 5, 10, 15):
        c.tick((X0, v * S), direction=(1, 0))
        c.label((X0, v * S), str(v), pos="left", size="small")
    for k in range(1, 11):
        x = X0 + k * W
        c.segment((x, 0), (x, A ** k * S), color="muted", width=2.2)
        c.point((x, P[k] * S), color="accent")
        if k in (1, 5, 10):
            c.label((x, 0), str(k), pos="below", size="small")
    c.label((X0 + 5.5 * W, -0.42), "k", pos="center", size="small")
