"""S23, Chapter 5, fig:space-axes (01-three-axes.md, def:right-handed-system).

Right-handed and left-handed axes. Method: (a) e1, e2, e3 drawn in the fixed view; the script checks
e1 x e2 = e3 and that the turn from x to y, seen from the tip of z, is counterclockwise on the page.
(b) the same picture with the labels x and y exchanged, which is the mirror image: there e1 x e2 = -e3.
"""

# The look of the S23 figures until mhb.figlib lands: vectors 0.8 pt, construction 0.4 pt, curves 1.2 pt,
# one accent colour with a light tint for regions, grey (muted) for construction, ink for the rest.
STYLE = (r"\tikzset{vec/.style={-{Stealth[length=6pt,width=4.6pt]}, line width=0.8pt},"
         r" constr/.style={draw=muted, line width=0.4pt}, curve/.style={line width=1.2pt},"
         r" lbl/.style={inner sep=1.8pt}, panelcap/.style={font=\small, anchor=north}}")

import math

from mhb.figlib import figure  # noqa: E402

# A fixed orthographic view of right-handed space with the z-axis up: the eye looks from azimuth AZ and
# elevation EL. The x-axis comes toward the reader at the lower left, the y-axis goes to the right.
AZ, EL = math.radians(38), math.radians(22)
EYE = (math.cos(EL) * math.cos(AZ), math.cos(EL) * math.sin(AZ), math.sin(EL))
RIGHT = (-math.sin(AZ), math.cos(AZ), 0.0)
UP = (-math.sin(EL) * math.cos(AZ), -math.sin(EL) * math.sin(AZ), math.cos(EL))


def d3(p, q):
    return sum(a * b for a, b in zip(p, q))


def proj(p):
    """Screen point of the space point p."""
    return (d3(p, RIGHT), d3(p, UP))


def depth(p):
    """Larger depth means nearer to the eye."""
    return d3(p, EYE)


def f(p, s=1.0, dx=0.0, dy=0.0):
    q = proj(p)
    return f"({q[0] * s + dx:.3f},{q[1] * s + dy:.3f})"


def add3(p, q, t=1.0):
    return tuple(a + t * b for a, b in zip(p, q))


def sub3(p, q):
    return tuple(a - b for a, b in zip(p, q))


def cross3(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def norm3(u):
    return math.sqrt(d3(u, u))


# The view keeps orientation: e1, e2, e3 appear counterclockwise around the origin as seen from the eye.
assert d3(cross3(RIGHT, UP), EYE) > 0.999


def axes(lx, ly, lz, s=1.0, dx=0.0, dy=0.0):
    tip = r"-{Stealth[length=4pt]}"
    return [rf"\draw[{tip}, ink, line width=0.5pt] {f((0, 0, 0), s, dx, dy)} -- {f((lx, 0, 0), s, dx, dy)} node[below left, lbl] {{$x$}};",
            rf"\draw[{tip}, ink, line width=0.5pt] {f((0, 0, 0), s, dx, dy)} -- {f((0, ly, 0), s, dx, dy)} node[right, lbl] {{$y$}};",
            rf"\draw[{tip}, ink, line width=0.5pt] {f((0, 0, 0), s, dx, dy)} -- {f((0, 0, lz), s, dx, dy)} node[above, lbl] {{$z$}};"]


def box_edges(a, b, c):
    """The 12 edges of the box [0,a] x [0,b] x [0,c], each with a flag: True if the edge is hidden.

    An edge is hidden when it lies on the far corner: for this view the far corner is (0, 0, 0) of the box
    seen from the first octant, so the three edges at the origin are hidden when the box is solid.
    """
    V = [(x, y, z) for x in (0, a) for y in (0, b) for z in (0, c)]
    far = min(V, key=depth)
    E = []
    for p in V:
        for q in V:
            if p < q and sum(1 for k in range(3) if p[k] != q[k]) == 1:
                E.append((p, q, far in (p, q)))
    assert len(E) == 12
    return E


def draw_box(a, b, c, s=1.0, dx=0.0, dy=0.0, vis="ink, line width=0.6pt", hid="constr, dashed"):
    """The box [0,a] x [0,b] x [0,c]: hidden edges first, in grey dashes, then the visible edges."""
    E = box_edges(a, b, c)
    out = [rf"\draw[{hid}] {f(p, s, dx, dy)} -- {f(q, s, dx, dy)};" for p, q, h in E if h]
    out += [rf"\draw[{vis}] {f(p, s, dx, dy)} -- {f(q, s, dx, dy)};" for p, q, h in E if not h]
    return out


def arc3(c, u, w, a0, a1, r, n=40):
    """Points of the arc c + r (cos t u + sin t w) for t from a0 to a1 (degrees); u, w orthonormal."""
    pts = []
    for k in range(n + 1):
        t = math.radians(a0 + (a1 - a0) * k / n)
        pts.append(add3(c, add3(tuple(r * math.cos(t) * x for x in u), tuple(r * math.sin(t) * x for x in w))))
    return pts

S = 1.6
SH = 5.2


ALT = ("Two systems of three axes with the z axis upwards. Left, (a), right-handed: x points to the front left and "
       "y to the right, and a curved arrow about the z axis turns from x to y, counterclockwise as seen from "
       "above. Right, (b), left-handed: x and y have changed places, and the curved arrow turns the other way.")


@figure("s23-space-axes", alt=ALT)
def tikz(_canvas) -> str:
    e1, e2, e3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    assert cross3(e1, e2) == e3
    # seen from above, the projected e1 -> e2 turn has positive area
    a, b = proj(e1), proj(e2)
    assert a[0] * b[1] - a[1] * b[0] > 0
    out = [STYLE]
    for k, (nx, ny) in enumerate([("x", "y"), ("y", "x")]):
        dx = k * SH
        tip = r"-{Stealth[length=4pt]}"
        out += [rf"\draw[{tip}, ink, line width=0.5pt] {f((0, 0, 0), S, dx)} -- {f((1.7, 0, 0), S, dx)} node[below left, lbl] {{${nx}$}};",
                rf"\draw[{tip}, ink, line width=0.5pt] {f((0, 0, 0), S, dx)} -- {f((0, 1.9, 0), S, dx)} node[right, lbl] {{${ny}$}};",
                rf"\draw[{tip}, ink, line width=0.5pt] {f((0, 0, 0), S, dx)} -- {f((0, 0, 1.6), S, dx)} node[above, lbl] {{$z$}};"]
        names = [r"\mathbf{e}_1", r"\mathbf{e}_2"] if k == 0 else [r"\mathbf{e}_2", r"\mathbf{e}_1"]
        out += [rf"\draw[vec, accent] {f((0, 0, 0), S, dx)} -- {f(e1, S, dx)} node[pos=0.6, above left=-1pt, lbl] {{${names[0]}$}};",
                rf"\draw[vec, accent] {f((0, 0, 0), S, dx)} -- {f(e2, S, dx)} node[pos=0.6, below, lbl] {{${names[1]}$}};",
                rf"\draw[vec, accent] {f((0, 0, 0), S, dx)} -- {f(e3, S, dx)} node[pos=0.6, left, lbl] {{$\mathbf{{e}}_3$}};"]
        pts = arc3((0, 0, 0.55), e1, e2, 10, 80, 0.75)
        if k == 1:
            pts = pts[::-1]
        out.append(r"\draw[ink, line width=0.6pt, -{Stealth[length=4pt]}] " + " -- ".join(f(p, S, dx) for p in pts) + ";")
    out.append(rf"\node[panelcap] at (0.6,-1.25) {{(a) right-handed}};")
    out.append(rf"\node[panelcap] at ({SH + 0.6:.2f},-1.25) {{(b) left-handed}};")
    return "\n".join(out)
