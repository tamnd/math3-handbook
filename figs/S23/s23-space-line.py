"""S23, Chapter 5, fig:space-line (03-lines-in-space.md, ex:space-line-two-points).

The line through A = (3, 0, 1) and B = (1, 4, 3) in space, with its shadow on the floor z = 0. Method:
r = a + t(b - a) with d = (-2, 4, 2); the script computes the points for t = 0, 1/2, 1 and their shadows
(x, y, 0), and checks that t = 1 gives B and t = 1/2 the midpoint (2, 2, 2).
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

S = 0.85


ALT = ("Axes x, y and z with a rising line in space. On it lie A with t equals 0, M with t equals one half and B "
       "with t equals 1, and the arrow d starts at A. Dashed vertical lines go from the three points down to three "
       "dots on the grey floor; these dots lie on a line, the shadow of the first.")


@figure("s23-space-line", alt=ALT)
def tikz(_canvas) -> str:
    A, B = (3, 0, 1), (1, 4, 3)
    D = sub3(B, A)
    pt = lambda t: add3(A, D, t)
    assert pt(1) == B and pt(0.5) == (2, 2, 2)
    sh = lambda p: (p[0], p[1], 0)
    out = [STYLE]
    floor = [(0, 0, 0), (4, 0, 0), (4, 5, 0), (0, 5, 0)]
    out.append(r"\fill[muted!10] " + " -- ".join(f(v, S) for v in floor) + " -- cycle;")
    out += axes(4.6, 5.8, 3.8, S)
    out.append(rf"\draw[constr, line width=0.8pt, muted] {f(sh(pt(-0.3)), S)} -- {f(sh(pt(1.3)), S)};")
    for t in (0, 0.5, 1):
        out.append(rf"\draw[constr, dashed] {f(pt(t), S)} -- {f(sh(pt(t)), S)};")
        out.append(rf"\fill[muted] {f(sh(pt(t)), S)} circle (1.2pt);")
    out.append(rf"\draw[curve, accent] {f(pt(-0.3), S)} -- {f(pt(1.3), S)};")
    out.append(rf"\draw[vec, ink] {f(A, S, 0, 0.0)} -- {f(add3(A, D, 0.35), S)} node[pos=0.5, above, lbl] {{$\mathbf{{d}}$}};")
    names = {0: r"A,\ t = 0", 0.5: r"M,\ t = \tfrac{1}{2}", 1: r"B,\ t = 1"}
    for t, nm in names.items():  # off the line, which rises to the right, and off the x-axis under A
        side = "above left" if t == 0 else "below right"
        out.append(rf"\fill[ink] {f(pt(t), S)} circle (1.6pt) node[{side}=0pt and 3pt, lbl, font=\small] {{${nm}$}};")
    return "\n".join(out)
