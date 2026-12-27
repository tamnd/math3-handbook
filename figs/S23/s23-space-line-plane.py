"""S23, Chapter 5, fig:space-line-plane (04-planes.md, ex:space-line-meets-plane).

The line r = (1, 1, 0) + t(1, 1, 2) meets the plane x - y + 2z = 4 at t = 1, in the point (2, 2, 2). Method:
put the line into the equation: 0 + 4t = 4. The part with t < 1 has x - y + 2z < 4 and lies behind the plane
(the normal (1, -1, 2) points toward the eye), so it is drawn first and dashed; then the tinted plane; then the
part with t > 1 and the meeting point in the accent.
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

S = 1.0


ALT = ("A tinted slanted plane x minus y plus 2z equals 4 and a steep line through it. The line meets the plane at "
       "the marked point (2, 2, 2). The part above this point is solid; the part below, with the point A, is "
       "dashed, since it lies behind the plane.")


@figure("s23-space-line-plane", alt=ALT)
def tikz(_canvas) -> str:
    A, D, N, c = (1, 1, 0), (1, 1, 2), (1, -1, 2), 4
    t0 = (c - d3(N, A)) / d3(N, D)
    M = add3(A, D, t0)
    assert t0 == 1 and M == (2, 2, 2) and depth(N) > 0
    u, w = (1, 1, 0), (-1, 1, 1)
    assert d3(N, u) == 0 and d3(N, w) == 0
    corners = [add3(add3(M, u, a), w, b) for a, b in ((-1.6, -1.2), (1.6, -1.2), (1.6, 1.2), (-1.6, 1.2))]
    out = [STYLE]
    out.append(rf"\draw[curve, ink, dashed] {f(add3(A, D, -0.4), S)} -- {f(M, S)};")
    out.append(r"\filldraw[fill=accent!12, fill opacity=0.85, draw=muted, line width=0.5pt] " + " -- ".join(f(p, S) for p in corners) + " -- cycle;")
    out.append(rf"\draw[curve, ink] {f(M, S)} -- {f(add3(A, D, 2.0), S)};")
    out.append(rf"\fill[ink] {f(A, S)} circle (1.5pt) node[right=2pt, lbl] {{$A$}};")
    out.append(rf"\fill[accent] {f(M, S)} circle (2.6pt) node[right=3pt, lbl] {{$(2, 2, 2)$}};")
    out.append(rf"\node[muted, font=\small, xshift=-29pt, yshift=39pt] at {f(M, S)} {{$x - y + 2z = 4$}};")
    return "\n".join(out)
