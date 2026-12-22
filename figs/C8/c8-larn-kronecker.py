"""C8, Chapter 10, fig:larn-kronecker. Orbits on the torus T^2 in the square of the two angles.

Each orbit is a straight line, cut where one of the angles passes a multiple of 2 pi. The program asserts that the
orbit for nu = (3, 2) closes after 2 pi and has 3 + 2 = 5 cuts, so 5 pieces with a start on the edge, and that the
largest gap of the crossings of phi_1 = 0 for nu = (1, sqrt 2) after 18 turns is less than 0.7.
"""

import math

import numpy as np

from mhb.figlib import figure, style

P = 2 * math.pi
R2 = math.sqrt(2)


def pieces(nu, start, T):
    """The pieces of the line start + t nu, 0 <= t <= T, in the square."""
    cuts = {0.0, T}
    for x, v in zip(start, nu):
        k = 1
        while (k * P - x) / v < T - 1e-12:
            cuts.add((k * P - x) / v)
            k += 1
    ts = sorted(cuts)
    out = []
    for s, t in zip(ts, ts[1:]):
        m = (s + t) / 2
        off = [P * math.floor((x + m * v) / P) for x, v in zip(start, nu)]
        out.append(tuple(tuple(x + u * v - o for x, v, o in zip(start, nu, off)) for u in (s, t)))
    return out


closed = pieces((3, 2), (0, 1), P)
assert len(closed) == 3 + 2 and abs(closed[-1][1][0] - P) < 1e-12 and abs(closed[-1][1][1] - 1) < 1e-12
dense = pieces((1, R2), (0, 0), 18 * P)
assert all(-1e-9 <= c <= P + 1e-9 for q in closed + dense for p in q for c in p)
hits = np.sort(np.array([R2 * P * k % P for k in range(18)] + [P]))
assert np.diff(hits).max() < 0.7

ALT = ("Two squares with the axes phi 1 and phi 2 from 0 to 2 pi. Left: five parallel slanted segments, one closed "
       "orbit, with a dot at the start on the left edge. Right: many parallel segments with a steeper slope that "
       "cover the square densely.")


@figure("c8-larn-kronecker", size=(5.1, 2.4), panels=2, share=False, alt=ALT)
def kronecker(a, b):
    for c, segs, w, s in ((a, closed, style.CURVE, (0, 1)), (b, dense, style.VECTOR, (0, 0))):
        c.axes(0, P * 1.04, 0, P * 1.04, xlabel=r"\varphi_1", ylabel=r"\varphi_2", xticks=(P,), yticks=(P,),
               xticklabels=(r"2\pi",), yticklabels=(r"2\pi",), zero="0")
        c.path([(P, 0), (P, P), (0, P)], color="muted", width=style.CTRL, dash="dashed")
        for p, q in segs:
            c.segment(p, q, color="accent", width=w)
        c.point(s, color="ink", r=1.8)
