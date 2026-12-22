"""T3, Chapter 2, fig:anzf-opening. The height log|zeta(sigma + it)| over -1 <= sigma <= 2, 0 <= t <= 40.

The value is computed on a grid with the finite sum of thm:anzf-zeta-em. The bands between the levels -2, -1.5, ..., 2.5
are filled with greys, darker for a lower height. A band is painted as a set of closed curves, which march() finds by
linear interpolation in the cells of the grid. Sets {H < L} are painted for L <= 0 and sets {H > L} for L > 0. By the
maximum principle a hole in one of them contains the pole or a zero, and the program checks that there are no holes.
It also checks that the zeros on the line sigma = 1/2 with t <= 40 are six, and that each lies in the darkest band."""

import math

import numpy as np

from mhb.figlib import BACK, FULL, figure

from _anzf import zeros, zeta

S = np.linspace(-1, 2, 61)
T = np.linspace(0, 40, 401)
H = np.array([np.log(np.abs(zeta(s + 1e-6 + 1j * T))) for s in S])
ZEROS = zeros(1, 40)
assert len(ZEROS) == 6 and abs(ZEROS[0] - 14.134725) < 1e-6
assert all(np.log(np.abs(zeta([0.5 + 1j * g])))[0] < -2 for g in ZEROS)
assert abs(H[0, -1] - 1.5 * math.log(40 / (2 * math.pi))) < 0.6
assert H[-1].max() < 0.5


def march(H, level):
    """The closed boundary curves of {H > level} as lists of points (t, sigma), with the set on their left side."""
    h = np.pad(H - level, 1, constant_values=-1.0)
    h[h == 0] = 1e-12
    t, s = np.r_[T[0], T, T[-1]], np.r_[S[0], S, S[-1]]
    step = {}

    def at(p, q):
        u = h[p] / (h[p] - h[q])
        return (t[p[1]] + u * (t[q[1]] - t[p[1]]), s[p[0]] + u * (s[q[0]] - s[p[0]]))

    for i in range(h.shape[0] - 1):
        for j in range(h.shape[1] - 1):
            c = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]         # counterclockwise in the (t, sigma) plane
            up = [h[p] > 0 for p in c]
            if all(up) or not any(up):
                continue
            out = [k for k in range(4) if up[k] and not up[(k + 1) % 4]]  # the boundary leaves the set on this edge
            back = [k for k in range(4) if not up[k] and up[(k + 1) % 4]]
            for k in out:
                m = min(back, key=lambda b: (b - k) % 4)
                a, b = (c[k], c[(k + 1) % 4]), (c[(m + 1) % 4], c[m])
                step[a] = b
    loops = []
    while step:
        first = p = next(iter(step))
        loop = []
        while p in step:
            loop.append(at(*p))
            p = step.pop(p)
        assert p == first
        loops.append(loop)
    return loops


def area(loop):
    x, y = np.array(loop).T
    return 0.5 * float(np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y))


ALT = ("A map of a long strip, with t from 0 to 40 to the right and sigma from -1 to 2 upwards. The lower edge is light "
       "for large t, and the upper part has a middle grey. Six dark spots lie on the dotted middle line sigma = 1/2, at "
       "t = 14.1, 21.0, 25.0, 30.4, 32.9 and 37.6. At the left edge there is a light spot at sigma = 1 and "
       "a dark corner at sigma = -1.")


def grey(k):
    return f"ink!{k}!white"


@figure("t3-anzf-opening", size=(FULL, 1.8), aspect="auto", alt=ALT)
def opening(c):
    c.polygon([(0, -1), (40, -1), (40, 2), (0, 2)], fill=grey(34), color=None, layer=BACK)
    for sign, levels in ((-1, ((0, 44), (-0.5, 55), (-1, 67), (-1.5, 80), (-2, 95))),
                         (1, ((0.5, 25), (1, 17), (1.5, 10), (2, 5), (2.5, 0)))):
        for level, k in levels:
            for loop in march(sign * H, sign * level):
                a = area(loop)
                assert abs(a) < 1e-4 or a * sign_of_outer > 0
                if abs(a) > 1e-4:
                    c.path(loop, closed=True, fill=grey(k), color=None, layer=BACK)
    for y, dash in ((0, "dashed"), (1, "dashed"), (0.5, "dotted")):
        c.segment((0, y), (40, y), color="ink", width=0.6, dash=dash)
    c.axes(0, 40, -1, 2, xlabel="t", ylabel=r"\sigma", origin=(0, -1), xticks=[0, 10, 20, 30, 40],
           yticks=[-1, 0, 0.5, 1, 2], yticklabels=["-1", "0", r"\frac{1}{2}", "1", "2"], over=0, zero="")


sign_of_outer = np.sign(area(max(march(H, -8.0), key=lambda u: abs(area(u)))))
