"""S23, Chapter 5, fig:space-skew (03-lines-in-space.md, thm:space-two-lines).

The same line l (an edge of a cube) and three choices of a second line m along another edge. Method: the
unit cube; l is the line x = 1, z = 1 along e2. (a) m is x = 1, y = 1 along e3: it meets l at (1, 1, 1).
(b) m is x = 0, z = 1 along e2: parallel. (c) m is x = 0, y = 1 along e3: not parallel and no common point,
since a common point needs x = 1 and x = 0. The script checks each case by the directions and by solving.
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

S = 2.2
SH = 5.0


ALT = ("Three cubes, each with a line l along the upper left front edge and a line m along another edge. (a), they "
       "meet: m is the vertical front edge and crosses l at a marked corner. (b), parallel: m is the upper back "
       "edge with the direction of l. (c), skew: m is the vertical edge on the right, which has another direction "
       "and does not meet l.")


@figure("s23-space-skew", alt=ALT)
def tikz(_canvas) -> str:
    l = ((1, 0, 1), (0, 1, 0))
    ms = [((1, 1, 0), (0, 0, 1)), ((0, 0, 1), (0, 1, 0)), ((0, 1, 0), (0, 0, 1))]
    par = lambda u, v: cross3(u, v) == (0, 0, 0)
    assert not par(l[1], ms[0][1]) and par(l[1], ms[1][1]) and not par(l[1], ms[2][1])
    # (a) meeting point: 1 + 0 = 1, t = 1, s = 1 gives (1, 1, 1) on both lines
    assert add3(l[0], l[1], 1) == add3(ms[0][0], ms[0][1], 1) == (1, 1, 1)
    # (c) the first component of l is always 1 and of m always 0, so no common point
    assert l[0][0] + 0 * l[1][0] == 1 and ms[2][0][0] + 0 * ms[2][1][0] == 0
    out = [STYLE]
    for k, m in enumerate(ms):
        dx = k * SH
        out += draw_box(1, 1, 1, S, dx, vis="muted, line width=0.5pt", hid="constr, dashed, muted!60")
        out.append(rf"\draw[curve, ink] {f(add3(l[0], l[1], -0.3), S, dx)} -- {f(add3(l[0], l[1], 1.3), S, dx)};")
        out.append(rf"\draw[curve, ink] {f(add3(m[0], m[1], -0.3), S, dx)} -- {f(add3(m[0], m[1], 1.3), S, dx)};")
        out.append(rf"\node[left, lbl] at {f(add3(l[0], l[1], -0.3), S, dx)} {{$\ell$}};")
        mt = add3(m[0], m[1], 1.3)
        out.append(rf"\node[above, lbl] at {f(mt, S, dx)} {{$m$}};")
    out.append(rf"\fill[accent] {f((1, 1, 1), S)} circle (2.6pt);")
    pts = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)] + [add3(m[0], m[1], -0.3) for m in ms]
    ylow = min(proj(p)[1] for p in pts) * S - 0.35
    for k, words in enumerate(["(a) they meet", "(b) parallel", "(c) skew"]):
        out.append(rf"\node[panelcap] at ({k * SH + 0.5:.2f},{ylow:.2f}) {{{words}}};")
    return "\n".join(out)
