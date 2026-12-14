"""Helpers for the figures of A1: points as TikZ coordinates, and an orthographic view of R^3.

A figure program imports this file with

    import os, sys
    sys.path.insert(0, os.path.dirname(__file__))
    from _space import ...

Every coordinate in a figure comes from a computation here or in the figure program, never from the eye.
"""

from __future__ import annotations

import math

ARROW = "-{Stealth[length=2.4mm,width=1.8mm]}"
SMALL = "-{Stealth[length=1.8mm,width=1.4mm]}"

# The fixed line weights of the figures: a vector is an arrow of 0.8 pt, a line or curve that the reader must
# look at is 1.2 pt, construction lines are thin grey (0.4 pt), and hidden edges in 3D are dotted.
VEC = "line width=0.8pt, " + ARROW
CURVE = "line width=1.2pt"
CONSTR = "muted, line width=0.4pt"
HIDDEN = "dash pattern=on 0.6pt off 1.4pt, line width=0.6pt"
TINT = "accent!12"          # the light tint of the accent for regions and planes


def f(x: float) -> str:
    """A number for TikZ, with three decimals and no minus zero."""
    s = f"{x:.3f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def pt(p) -> str:
    """A point of the plane as a TikZ coordinate."""
    return f"({f(p[0])},{f(p[1])})"


def add(*vs):
    return tuple(sum(c) for c in zip(*vs))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def mul(c, v):
    return tuple(c * x for x in v)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def norm(a):
    return math.sqrt(dot(a, a))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def unit(a):
    n = norm(a)
    return tuple(x / n for x in a)


class View:
    """An orthographic view of R^3. The eye looks from the direction with azimuth `az` (degrees from the x axis
    towards the y axis) and elevation `el` (degrees above the xy plane); `scale` is centimetres for one unit."""

    def __init__(self, az: float = 30.0, el: float = 20.0, scale: float = 1.0):
        a, e = math.radians(az), math.radians(el)
        self.right = (-math.sin(a), math.cos(a), 0.0)
        self.up = (-math.sin(e) * math.cos(a), -math.sin(e) * math.sin(a), math.cos(e))
        self.eye = (math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e))
        self.scale = scale

    def xy(self, p):
        return (self.scale * dot(p, self.right), self.scale * dot(p, self.up))

    def __call__(self, p) -> str:
        return pt(self.xy(p))

    def depth(self, p) -> float:
        """Larger is nearer to the eye."""
        return dot(p, self.eye)

    def axes(self, length=(3, 3, 3), names=("x", "y", "z"), neg: float = 0.0, style: str = "muted") -> str:
        """The three axes from -neg to length, with their names at the tips."""
        out = []
        for k in range(3):
            a = [0.0, 0.0, 0.0]
            b = [0.0, 0.0, 0.0]
            a[k], b[k] = -neg, length[k]
            tip = [0.0, 0.0, 0.0]
            tip[k] = length[k] * 1.07
            out.append(f"\\draw[{style},{SMALL}] {self(a)} -- {self(b)};")
            out.append(f"\\node[{style}] at {self(tip)} {{${names[k]}$}};")
        return "\n".join(out)

    def poly(self, pts, opts: str) -> str:
        return f"\\draw[{opts}] " + " -- ".join(self(p) for p in pts) + " -- cycle;"


def panel_label(text: str, at) -> str:
    """The label under a panel of a row of panels, as "(a) one vector": a few words, no sentence."""
    return f"\\node[ink, font=\\small, anchor=north] at {pt(at)} {{{text}}};"


def grid(x0: int, x1: int, y0: int, y1: int, style: str = "muted!35, very thin") -> str:
    """Grid lines of the plane at the integers, and the two axes."""
    out = [f"\\draw[{style}] ({x0},{y0}) grid ({x1},{y1});"]
    out.append(f"\\draw[muted,{SMALL}] ({x0 - 0.3},0) -- ({x1 + 0.4},0);")
    out.append(f"\\draw[muted,{SMALL}] (0,{y0 - 0.3}) -- (0,{y1 + 0.4});")
    return "\n".join(out)


def column(entries, at, name: str = "", scale: float = 1.0) -> str:
    """A column of numbers in brackets as a TikZ node."""
    body = r" \\ ".join(str(e) for e in entries)
    lhs = f"{name} = " if name else ""
    return (f"\\node[ink, scale={scale}] at {pt(at)} "
            f"{{${lhs}\\begin{{bmatrix}} {body} \\end{{bmatrix}}$}};")


def right_angle(corner, d1, d2, size: float = 0.22, view=None) -> str:
    """The small square that marks a right angle at `corner` between the directions d1 and d2."""
    a = add(corner, mul(size, unit(d1)))
    b = add(corner, mul(size, unit(d1)), mul(size, unit(d2)))
    c = add(corner, mul(size, unit(d2)))
    if view is None:
        return f"\\draw[ink, thin] {pt(a)} -- {pt(b)} -- {pt(c)};"
    return f"\\draw[ink, thin] {view(a)} -- {view(b)} -- {view(c)};"


def arc(center, r, a0, a1, opts: str = "ink, thin") -> str:
    """An arc of a circle in the plane from angle a0 to a1 (degrees)."""
    return f"\\draw[{opts}] {pt(add(center, (r * math.cos(math.radians(a0)), r * math.sin(math.radians(a0)))))} " \
           f"arc[start angle={f(a0)}, end angle={f(a1)}, radius={f(r)}];"


def angle_of(v) -> float:
    return math.degrees(math.atan2(v[1], v[0]))
