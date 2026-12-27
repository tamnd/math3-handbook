"""S23, Chapter 5, fig:space-plane-intercepts (04-planes.md, ex:space-plane-intercepts).

The plane 2x + 3y + 6z = 12 meets the axes at (6, 0, 0), (0, 4, 0) and (0, 0, 2). Method: the script checks the
three points, and draws in depth order: the origin lies behind the plane (2.0 + 3.0 + 6.0 < 12 and
the normal points toward the eye), so the axes from O to the three points go first, then the tinted
triangle, then the parts of the axes beyond it.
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

S = 0.72


ALT = ("Axes x, y and z in space and a tinted triangle whose corners lie on the axes at (6, 0, 0), (0, 4, 0) and "
       "(0, 0, 2). The parts of the axes between the origin O and these corners are dashed, since they lie behind "
       "the triangle.")


@figure("s23-space-plane-intercepts", alt=ALT)
def tikz(_canvas) -> str:
    N, c = (2, 3, 6), 12
    X, Y, Z = (6, 0, 0), (0, 4, 0), (0, 0, 2)
    assert all(d3(N, p) == c for p in (X, Y, Z))
    assert depth(N) > 0 and d3(N, (0, 0, 0)) < c
    out = [STYLE]
    for p in (X, Y, Z):
        out.append(rf"\draw[ink, line width=0.5pt, dashed] {f((0, 0, 0), S)} -- {f(p, S)};")
    out.append(r"\filldraw[fill=accent!14, fill opacity=0.7, draw=accent, line width=0.8pt] " + " -- ".join(f(p, S) for p in (X, Y, Z)) + " -- cycle;")
    tip = r"-{Stealth[length=4pt]}"
    out += [rf"\draw[{tip}, ink, line width=0.5pt] {f(X, S)} -- {f((7.2, 0, 0), S)} node[below left, lbl] {{$x$}};",
            rf"\draw[{tip}, ink, line width=0.5pt] {f(Y, S)} -- {f((0, 5.4, 0), S)} node[right, lbl] {{$y$}};",
            rf"\draw[{tip}, ink, line width=0.5pt] {f(Z, S)} -- {f((0, 0, 3.4), S)} node[above, lbl] {{$z$}};"]
    out += [rf"\fill[ink] {f(X, S)} circle (1.6pt) node[above left=1pt, lbl] {{$(6, 0, 0)$}};",
            rf"\fill[ink] {f(Y, S)} circle (1.6pt) node[below=2pt, lbl] {{$(0, 4, 0)$}};",
            rf"\fill[ink] {f(Z, S)} circle (1.6pt) node[right=2pt, lbl] {{$(0, 0, 2)$}};",
            rf"\node[below left, lbl] at {f((0, 0, 0), S)} {{$O$}};"]
    return "\n".join(out)
