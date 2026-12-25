"""C8, Chapter 4, fig:sosc-well. A strict minimum of the potential and the level curves of the energy.

U(q) = q^2/2 - q^3/3 has a minimum at 0 and a maximum at 1 with U(1) = 1/6. The levels E = 0.02, 0.07, 0.13 are drawn
as closed curves v = +-sqrt(2(E - U)) between the two roots q- < 0 < q+ < 1 of U = E, with q = m - r cos s so that the
points crowd near the turning points. The level 1/6 passes through (1, 0) and has its left end at q = -1/2.
"""

import numpy as np

from mhb.figlib import figure, style


def U(q):
    return q * q / 2 - q**3 / 3


assert abs(U(1.0) - 1 / 6) < 1e-15 and abs(U(-0.5) - 1 / 6) < 1e-15
LEVELS = (0.02, 0.07, 0.13)


def ends(E):
    r = np.sort(np.roots([-1 / 3, 1 / 2, 0, -E]).real)
    assert r[0] < 0 < r[1] < 1 < r[2] and np.max(np.abs(U(r) - E)) < 1e-10
    return r[0], r[1]


def loop(E):
    lo, hi = ends(E)
    s = np.linspace(0, 2 * np.pi, 241)
    q = (lo + hi) / 2 - (hi - lo) / 2 * np.cos(s)
    v = np.sqrt(np.maximum(2 * (E - U(q)), 0)) * np.sign(np.sin(s))
    return list(zip(q.tolist(), v.tolist()))


# 2(1/6 - U) = (2/3)(q - 1)^2 (q + 1/2), so the level 1/6 is v = +-(q - 1) sqrt((2/3)(q + 1/2))
SEP = [((s * s - 0.5), (s * s - 1.5) * s * np.sqrt(2 / 3)) for s in np.linspace(-1.37, 1.37, 241)]
assert all(abs(v * v / 2 + U(q) - 1 / 6) < 1e-12 for q, v in SEP)

ALT = ("Two panels. In the first, a potential curve with a valley at q = 0 and a hill of height one sixth at q = 1; "
       "three horizontal lines lie in the valley. In the second, three closed curves around the origin of the plane "
       "of q and v, inside a dashed curve that crosses itself at the point one on the q axis.")


@figure("c8-sosc-well", size=(5.2, 2.5), panels=2, share=False, aspect="auto", alt=ALT)
def well(a, b):
    a.view(-0.95, 1.75, -0.06, 0.36)
    a.axes(-0.75, 1.5, -0.02, 0.31, xlabel="q", ylabel="U", xticks=(1,), yticks=(1 / 6,),
           yticklabels=(r"\frac16",), zero="", over=0.0)
    for E in LEVELS:
        lo, hi = ends(E)
        a.segment((lo, E), (hi, E), color="ink", width=style.CTRL)
    a.segment((0, 1 / 6), (1, 1 / 6), color="muted", width=style.CTRL, dash="dashed")
    a.curve([(q, U(q)) for q in np.linspace(-0.69, 1.41, 200)])
    a.point((1, 1 / 6), r=1.7)
    b.view(-0.95, 1.75, -0.78, 0.86)
    b.axes(-0.75, 1.5, -0.7, 0.7, xlabel="q", ylabel="v", xticks=(), yticks=(), zero="", over=0.0)
    for E in LEVELS:
        b.path(loop(E), color="accent", width=style.VECTOR)
    b.path(SEP, color="ink", width=style.VECTOR, dash="dashed")
    b.point((0, 0), r=1.7)
    b.point((1, 0), "1", pos="below", size="footnotesize", r=1.7, gap=6)
