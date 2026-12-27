"""S23, Chapter 5, fig:space-box (01-three-axes.md, ex:space-point-box).

The point P = (3, 4, 2) is reached from O by 3 steps along x, 4 along y and 2 up z; the box with opposite
corners O and P shows the three numbers. Method: the path O -> (3,0,0) -> (3,4,0) -> P; the script checks
that the three steps add up to the position vector of P and that each step is a multiple of e1, e2, e3.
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
SH = 5.6


ALT = ("Three panels with axes x, y and z in space. (a), 3 along x: an arrow 3 e1. (b), then 4 along y: an arrow 4 "
       "e2 goes on from its end. (c), then 2 up: an arrow 2 e3 goes on to the point P (3, 4, 2), which is a corner "
       "of a box drawn along the axes with the opposite corner at the origin.")


@figure("s23-space-box", alt=ALT)
def tikz(_canvas) -> str:
    steps = [(P[0], 0, 0), (0, P[1], 0), (0, 0, P[2])]
    pts = [(0, 0, 0)]
    for st in steps:
        assert sum(1 for x in st if x) == 1
        pts.append(add3(pts[-1], st))
    assert pts[-1] == P
    out = [STYLE]
    for k in range(3):
        dx = k * SH
        out += axes(4.0, 5.2, 2.9, S, dx)
        for n in range(1, 4):
            out.append(rf"\fill[muted] {f((n, 0, 0), S, dx)} circle (0.9pt);")
        for n in range(1, 5):
            out.append(rf"\fill[muted] {f((0, n, 0), S, dx)} circle (0.9pt);")
        for n in range(1, 3):
            out.append(rf"\fill[muted] {f((0, 0, n), S, dx)} circle (0.9pt);")
        if k == 2:
            out += draw_box(*P, S, dx, vis="ink, line width=0.5pt")
        for j in range(k + 1):
            out.append(rf"\draw[vec, accent] {f(pts[j], S, dx)} -- {f(pts[j + 1], S, dx)};")
    labels = [(r"3\mathbf{e}_1", "above left"), (r"4\mathbf{e}_2", "below"), (r"2\mathbf{e}_3", "right")]
    for k in range(3):
        for j in range(k + 1):
            mid = tuple((a + b) / 2 for a, b in zip(pts[j], pts[j + 1]))
            out.append(rf"\node[{labels[j][1]}, lbl, accent, font=\small] at {f(mid, S, k * SH)} {{${labels[j][0]}$}};")
    out.append(rf"\fill[ink] {f(P, S, 2 * SH)} circle (1.6pt) node[above=2pt, lbl, fill=white, rounded corners=1pt] {{$P(3, 4, 2)$}};")
    for k, words in enumerate(["(a) 3 along $x$", "(b) then 4 along $y$", "(c) then 2 up"]):
        out.append(rf"\node[panelcap] at ({k * SH + 1.0:.2f},-1.6) {{{words}}};")
    return "\n".join(out)
