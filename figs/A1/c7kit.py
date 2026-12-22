"""Shared drawing for the figures of A1, Chapter 7 (no figure here): the parallelepiped on three vectors in space,
with its hidden edges dashed, and the signed area of a parallelogram in the plane.

Every corner is computed here from the edge vectors, so a drawing cannot disagree with the numbers of its caption.
"""

import itertools

import numpy as np

from mhb.figlib import Camera, style


def corners(u, v, w):
    """The eight corners i u + j v + k w of the parallelepiped, keyed by (i, j, k) in {0, 1}^3."""
    u, v, w = (np.asarray(x, float) for x in (u, v, w))
    return {k: k[0] * u + k[1] * v + k[2] * w for k in itertools.product((0, 1), repeat=3)}


def hidden_edges(u, v, w, view):
    """The edges of the parallelepiped on u, v, w that the camera `view` cannot see: those whose two faces both turn
    away from the eye. An edge joins the corners k and m that differ in place j; it is keyed by (k, m)."""
    u, v, w = (np.asarray(x, float) for x in (u, v, w))
    vecs = [u, v, w]
    s = np.sign(u @ np.cross(v, w))
    normals = [s * np.cross(vecs[(j + 1) % 3], vecs[(j + 2) % 3]) for j in range(3)]   # outward on the face k_j = 1
    eye = Camera(*view).eye

    def seen(j, side):                # the face k_j = side
        return (normals[j] if side else -normals[j]) @ eye > 1e-12

    out = set()
    for k in itertools.product((0, 1), repeat=3):
        for j in range(3):
            if k[j]:
                continue
            m = tuple(1 if i == j else k[i] for i in range(3))
            a, b = [i for i in range(3) if i != j]
            if not seen(a, k[a]) and not seen(b, k[b]):
                out.add((k, m))
    return out


def box(c, u, v, w, view, skip_origin: bool = True, width: float = 0.4):
    """The twelve edges of the parallelepiped on u, v, w: the hidden ones dotted in grey, the others in ink. With
    skip_origin the three edges at the origin are left out, for arrows drawn on top."""
    cs = corners(u, v, w)
    hid = hidden_edges(u, v, w, view)
    for k in cs:                      # the twelve edges join corners that differ in one place
        for j in range(3):
            if k[j]:
                continue
            m = tuple(1 if i == j else k[i] for i in range(3))
            if skip_origin and sum(k) == 0:
                continue
            if (k, m) in hid:
                c.segment3(cs[k], cs[m], color="muted", width=0.6, dash="hidden")
            else:
                c.segment3(cs[k], cs[m], width=width)
    return cs, hid


def det2(u, v) -> float:
    """The signed area u1 v2 - u2 v1 of the parallelogram on u and v."""
    return u[0] * v[1] - u[1] * v[0]


def turn(c, u, v, r: float = 0.55, color: str = "accent"):
    """A small arc with an arrow tip that turns from the direction of u to the direction of v, the short way."""
    a0 = np.degrees(np.arctan2(u[1], u[0]))
    a1 = np.degrees(np.arctan2(v[1], v[0]))
    if a1 - a0 > 180:
        a1 -= 360
    if a0 - a1 > 180:
        a1 += 360
    ts = np.linspace(np.radians(a0), np.radians(a1), 40)
    pts = [(r * np.cos(t), r * np.sin(t)) for t in ts]
    c.path(pts, color=color, width=style.CTRL, arrow="->")
