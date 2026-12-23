"""G12, Chapter 11, fig:ncss-restricted.

The restricted roots of SL(3, R), SU(2, 1) and SU(3, 2) with their multiplicities, and one chamber.

The program computes the roots and multiplicities from the joint eigenspaces of ad H on the Lie algebras.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure, tint


def null(a, tol=1e-9):
    s, v = np.linalg.svd(a)[1:]
    return v[int((s > tol).sum()):]


def algebra(n, form=None):
    """A real basis of sl(n, R), or of su(form)."""
    units = [np.eye(1, n * n, k).reshape(n, n) for k in range(n * n)]
    if form is None:
        return [m.astype(complex) for m in (np.tensordot(r, np.array(units), 1)
                                            for r in null(np.array([[np.trace(u) for u in units]])))]
    gens = [z * u for u in units for z in (1, 1j)]
    rows = [np.concatenate([(m.conj().T @ form + form @ m).ravel(), [np.trace(m)]]) for m in gens]
    mat = np.array([np.concatenate([r.real, r.imag]) for r in rows]).T
    return [sum(x * m for x, m in zip(v, gens)) for v in null(mat)]


def roots(basis, torus):
    b = np.array([np.concatenate([m.real.ravel(), m.imag.ravel()]) for m in basis]).T
    ads = []
    for h in torus:
        im = [h @ m - m @ h for m in basis]
        rhs = np.array([np.concatenate([m.real.ravel(), m.imag.ravel()]) for m in im]).T
        ads.append(np.linalg.lstsq(b, rhs, rcond=None)[0])
    out = {}
    for v in itertools.product(range(-2, 3), repeat=len(torus)):
        d = len(null(np.concatenate([a - x * np.eye(len(basis)) for a, x in zip(ads, v)])))
        if d and any(v):
            out[v] = d
    zero = len(null(np.concatenate(ads)))
    assert sum(out.values()) + zero == len(basis)
    return out


def boost(n, i, j):
    m = np.zeros((n, n))
    m[i, j] = m[j, i] = 1
    return m


SL3 = roots(algebra(3), [np.diag([1.0, -1, 0]), np.diag([0.0, 1, -1])])
SU21 = roots(algebra(3, np.diag([1.0, 1, -1])), [boost(3, 0, 2)])
SU32 = roots(algebra(5, np.diag([1.0, 1, 1, -1, -1])), [boost(5, 0, 3), boost(5, 1, 4)])
assert SL3 == {v: 1 for v in ((2, -1), (-1, 2), (1, 1), (-2, 1), (1, -2), (-1, -1))}
assert SU21 == {(1,): 2, (-1,): 2, (2,): 1, (-2,): 1}
PM = (1, -1)
assert SU32 == {**{(s, t): 2 for s in PM for t in PM}, **{(s, 0): 2 for s in PM}, **{(0, s): 2 for s in PM},
                **{(2 * s, 0): 1 for s in PM}, **{(0, 2 * s): 1 for s in PM}}
A1, A2 = np.array([1.0, 0.0]), np.array([-0.5, math.sqrt(3) / 2])
G = np.linalg.inv(np.array([[2.0, -1.0], [-1.0, 2.0]]))
ALT = ("Three pictures of arrows from one point with numbers at their tips. The first has six arrows to the corners of a "
       "regular hexagon, all with 1. The second has two short arrows with 2 and two long arrows with 1 on one line. The "
       "third has twelve arrows in eight directions with the numbers 1 and 2. A wedge is shaded in the first and the third "
       "picture, and a half line in the second.")


def sector(r, a, b):
    t = np.radians(np.linspace(a, b, 25))
    return [(0, 0)] + [(r * math.cos(x), r * math.sin(x)) for x in t]


@figure("g12-ncss-restricted", size=(FULL, 2.6), panels=3, ratios=(1.0, 0.95, 1.15), share=False, alt=ALT)
def picture(a, b, c):
    a.polygon(sector(1.6, 30, 90), fill=tint("accent", 0.8), color=None, layer=0)
    for v, m in SL3.items():
        x = G @ np.array(v)
        p = x[0] * A1 + x[1] * A2
        assert abs(p @ p - 1) < 1e-9
        a.arrow((0, 0), tuple(p), color="ink", width=1.0)
        a.label(tuple(p), str(m), pos=math.degrees(math.atan2(p[1], p[0])), gap=4)
    a.label((1.38 * math.cos(math.radians(76)), 1.38 * math.sin(math.radians(76))), r"\mathfrak{a}^+", pos="center")
    b.polygon([(0, -0.11), (2.75, -0.11), (2.75, 0.11), (0, 0.11)], fill=tint("accent", 0.65), color=None, layer=0)
    for (v,), m in SU21.items():
        b.arrow((0, 0), (v, 0), color="ink", width=1.0)
        b.label((v, 0), str(m), pos="above", gap=5)
        b.label((v, 0), {1: r"\lambda", 2: r"2\lambda", -1: r"-\lambda", -2: r"-2\lambda"}[v], pos="below", gap=6)
    b.label((2.75, 0), r"\mathfrak{a}^+", pos="right", gap=4)
    c.polygon([(0, 0), (2.75, 0), (2.75, 2.35), (2.35, 2.35)], fill=tint("accent", 0.8), color=None, layer=0)
    for v, m in SU32.items():
        c.arrow((0, 0), v, color="ink", width=1.0)
        if sorted(map(abs, v)) == [0, 1]:
            c.label(v, str(m), pos="above" if v[0] else "right", gap=4)
        else:
            c.label(v, str(m), pos=math.degrees(math.atan2(v[1], v[0])), gap=4)
    c.label((2.3, 1.45), r"\mathfrak{a}^+", pos="center")
    for x in (a, b, c):
        x.point((0, 0), r=1.8)
    a.caption, b.caption, c.caption = r"$SL(3, \mathbb{R})$", "$SU(2, 1)$", "$SU(3, 2)$"
