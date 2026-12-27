"""S23, Chapter 5, fig:space-diagonal (01-three-axes.md, thm:space-length).

The length of OP for P = (3, 4, 2) by Pythagoras twice. Method: Q = (3, 4, 0); the triangle O, (3,0,0), Q
has a right angle at (3,0,0) and gives |OQ| = 5; the triangle O, Q, P has a right angle at Q and gives
|OP| = sqrt(25 + 4) = sqrt(29). The script checks both right angles by dot products.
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

P = (3, 4, 2)
S = 0.72
SH = 4.8


ALT = ("The same box twice. Left, (a), on the floor: a tinted right triangle on the floor has the sides 3 and 4, "
       "and its longest side from O to Q is 5. Right, (b), standing up: a tinted right triangle stands on OQ "
       "equals 5 with the vertical side QP equals 2, and its longest side from O to P is the square root of 29.")


@figure("s23-space-diagonal", alt=ALT)
def tikz(_canvas) -> str:
    O, X, Q = (0, 0, 0), (P[0], 0, 0), (P[0], P[1], 0)
    assert d3(sub3(O, X), sub3(Q, X)) == 0 and d3(sub3(O, Q), sub3(P, Q)) == 0
    assert norm3(Q) == 5 and abs(norm3(P) - math.sqrt(29)) < 1e-12
    out = [STYLE]
    for k in range(2):
        dx = k * SH
        floor = [(0, 0, 0), (P[0], 0, 0), (P[0], P[1], 0), (0, P[1], 0)]
        out.append(r"\fill[muted!12] " + " -- ".join(f(v, S, dx) for v in floor) + " -- cycle;")
        out += draw_box(*P, S, dx, vis="muted, line width=0.5pt", hid="constr, dashed, muted!60")
        tri = [O, X, Q] if k == 0 else [O, Q, P]
        out.append(r"\filldraw[fill=accent!12, draw=ink, line width=0.6pt] " + " -- ".join(f(v, S, dx) for v in tri) + " -- cycle;")
        corner = X if k == 0 else Q
        u = sub3(tri[0], corner)
        w = sub3(tri[2], corner)
        u = tuple(0.3 * x / norm3(u) for x in u)
        w = tuple(0.3 * x / norm3(w) for x in w)
        out.append(rf"\draw[constr] {f(add3(corner, u), S, dx)} -- {f(add3(add3(corner, u), w), S, dx)} -- {f(add3(corner, w), S, dx)};")
        out.append(rf"\node[above left, lbl] at {f(O, S, dx)} {{$O$}};")
    out += [rf"\node[above left, lbl, font=\small] at {f((1.5, 0, 0), S)} {{$3$}};",
            rf"\node[below right, lbl, font=\small] at {f((3, 2, 0), S)} {{$4$}};",
            rf"\node[above right, lbl, accent, font=\small] at {f((1.5, 2, 0), S)} {{$5$}};",
            rf"\node[below right, lbl] at {f(Q, S)} {{$Q$}};",
            rf"\node[below right, lbl] at {f(Q, S, SH)} {{$Q$}};",
            rf"\node[below right, lbl] at {f(P, S, SH)} {{$P$}};",
            rf"\node[right, lbl, font=\small] at {f((3, 4, 1), S, SH)} {{$2$}};",
            rf"\node[left, lbl, font=\small] at {f((1.5, 2, 0), S, SH)} {{$5$}};",
            rf"\node[below=1pt, lbl, accent, font=\small] at {f((1.8, 2.4, 1.2), S, SH)} {{$\sqrt{{29}}$}};"]
    out.append(rf"\node[panelcap] at (1.2,-1.7) {{(a) on the floor: $OQ = 5$}};")
    out.append(rf"\node[panelcap] at ({SH + 1.2:.2f},-1.7) {{(b) standing up: $OP = \sqrt{{29}}$}};")
    return "\n".join(out)
