"""C6, Chapter 6, fig:tfrq-wigner. The Wigner distribution of two pulses at -3/2 and 3/2.

With h(t) = 2^(1/4) exp(-pi t^2) and d = 3/2 it is W(x - d, xi) + W(x + d, xi) + 2 cos(4 pi d xi) W(x, xi) for
W(x, xi) = 2 exp(-2 pi (x^2 + xi^2)). The program compares this formula with the integral at five points, and checks the
value 4 at the origin and 2 at the pulses. The tints start at the values 0.1, 0.5, 1 and 1.5, and the hatched regions
are those with values below -0.1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

D = 1.5


def bump(x, xi):
    return 2 * np.exp(-2 * np.pi * (x * x + xi * xi))


def wigner(x, xi):
    return bump(x - D, xi) + bump(x + D, xi) + 2 * np.cos(4 * np.pi * D * xi) * bump(x, xi)


def f(t):
    return 2 ** 0.25 * (np.exp(-np.pi * (t - D) ** 2) + np.exp(-np.pi * (t + D) ** 2))


S = np.arange(-12, 12, 0.002)
for px, pxi in ((0, 0), (1.5, 0), (0, 1 / 6), (0.2, 0.3), (1.2, -0.25)):
    integral = np.sum(f(px + S / 2) * f(px - S / 2) * np.cos(2 * np.pi * S * pxi)) * 0.002
    assert abs(integral - wigner(px, pxi)) < 1e-9
assert abs(wigner(0, 0) - 4) < 1e-5 and abs(wigner(D, 0) - 2) < 1e-5 and wigner(0, 1 / (4 * D)) < -0.1


def loops(z, xs, ys, lv):
    """The border of the set {z >= lv}: the closed loops of marching squares, with the set on their left."""
    z = np.pad(z, 1, constant_values=lv - 1e-9)
    xs = [xs[0], *xs, xs[-1]]
    ys = [ys[0], *ys, ys[-1]]

    def cut(p, q):
        a, b = z[p], z[q]
        t = (lv - a) / (b - a)
        return (xs[p[1]] + t * (xs[q[1]] - xs[p[1]]), ys[p[0]] + t * (ys[q[0]] - ys[p[0]]))

    go = {}
    for i in range(z.shape[0] - 1):
        for j in range(z.shape[1] - 1):
            c = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]
            up = [z[p] >= lv for p in c]
            leave = [k for k in range(4) if up[k] and not up[k - 3]]
            enter = [k for k in range(4) if not up[k] and up[k - 3]]
            if len(leave) == 2 and sum(z[p] for p in c) < 4 * lv:
                enter = [(k + 3) % 4 for k in leave]
            elif len(leave) == 2:
                enter = [(k + 1) % 4 for k in leave]
            for a, b in zip(leave, enter, strict=True):
                go[frozenset((c[a], c[a - 3]))] = (frozenset((c[b], c[b - 3])), cut(c[a], c[a - 3]))
    out = []
    while go:
        start = e = next(iter(go))
        loop = []
        while e in go:
            e, p = go.pop(e)
            loop.append(p)
        assert e == start
        out.append(loop)
    return out


def joined(parts):
    """One closed path through all loops and back to the first point after each, so that holes stay holes."""
    return [p for q in parts for p in (*q, q[0], parts[0][0])]


ALT = ("Two round dark spots at x = -3/2 and x = 3/2 on the axis xi = 0. Between them, around x = 0, a stack of flat "
       "horizontal spots, dark and hatched in turn. The darkest spot is at the origin. The hatched spots with dashed "
       "borders are negative, the first ones at xi = -1/6 and xi = 1/6.")


@figure("c6-tfrq-wigner", size=(FULL * 0.8, 2.4), alt=ALT)
def two_pulses(c):
    xs, ys = np.linspace(-2.4, 2.4, 121), np.linspace(-1, 1, 151)
    z = wigner(xs[None, :], ys[:, None])
    c.axes(-2.4, 2.4, -1, 1, xlabel="x", ylabel=r"\xi", xticks=[-1.5, 0, 1.5], yticks=[-1, -0.333333, 0, 0.333333, 1],
           xticklabels=[r"-\tfrac32", "0", r"\tfrac32"], yticklabels=["-1", r"-\tfrac13", "0", r"\tfrac13", "1"],
           over=0.12, origin=(-2.4, -1))
    for lv, k in ((0.1, 0.8), (0.5, 0.6), (1, 0.35), (1.5, 0.05)):
        c.path(joined(loops(z, xs, ys, lv)), color=None, closed=True, fill=tint("accent", k), layer=1)
    for loop in loops(-z, xs, ys, 0.1):
        c.polyline([*loop, loop[0]], color="ink", width=0.5, dash="densely dashed")
    step = 0.01
    for k in range(-60, 61):
        line = [(t, k * 0.06 + t) for t in np.arange(-0.8, 0.8, step)]
        inside = [bool(wigner(*p) < -0.1) for p in line]
        ends = [i for i in range(1, len(line)) if inside[i] != inside[i - 1]]
        for i, j in zip(ends[::2], ends[1::2], strict=True):
            c.segment(line[i], line[j - 1], color="muted", width=0.4)
