"""S23, Chapter 7, fig:plane-turn (04-reflections.md, multiplication by i is a quarter turn).

(a) z = 3 + i and iz = -1 + 3i: the arrow of iz is the arrow of z turned by 90 degrees about 0, as for the
vectors (a, b) and (-b, a) of Chapter 3. (b) A small house multiplied by i, by -1 and by -i: four quarter turns
bring it back. Method: the script multiplies the points with Python complex numbers, checks that z and iz have
the same modulus and a zero dot product, and checks that i^4 = 1 maps the house onto itself.
"""
import math

from mhb.figlib import figure  # noqa: E402

# The look of the S23 figures until mhb.figlib lands: vectors 0.8 pt, construction 0.4 pt, curves 1.2 pt,
# one accent colour with a light tint for regions, grey (muted) for construction, ink for the rest.
STYLE = (r"\tikzset{vec/.style={-{Stealth[length=6pt,width=4.6pt]}, line width=0.8pt},"
         r" constr/.style={draw=muted, line width=0.4pt}, curve/.style={line width=1.2pt},"
         r" lbl/.style={inner sep=1.8pt}, panelcap/.style={font=\small, anchor=north}}")

S = 0.7  # cm for one unit of the grid


def P(p, dx=0.0):
    """TikZ point for the plane point p, moved dx units to the right (for panels)."""
    return f"({(p[0] + dx) * S:.3f},{p[1] * S:.3f})"


def grid(x0, y0, x1, y1, dx=0.0):
    return rf"\draw[constr, draw=muted!45, step={S}] {P((x0, y0), dx)} grid {P((x1, y1), dx)};"


def axes(x0, y0, x1, y1, dx=0.0, names=("$x$", "$y$")):
    """Two axes with arrow tips; names are the labels at the tips (Re and Im for the complex plane)."""
    out = [rf"\draw[constr, draw=muted, -{{Stealth[length=4pt]}}] {P((x0, 0), dx)} -- {P((x1, 0), dx)};",
           rf"\draw[constr, draw=muted, -{{Stealth[length=4pt]}}] {P((0, y0), dx)} -- {P((0, y1), dx)};"]
    if names:
        out += [rf"\node[below, lbl, muted] at {P((x1, 0), dx)} {{{names[0]}}};",
                rf"\node[left, lbl, muted] at {P((0, y1), dx)} {{{names[1]}}};"]
    return out


def ticks(xs, ys, dx=0.0, size=0.08):
    """Small tick marks with their numbers on the axes."""
    out = []
    for x in xs:
        out += [rf"\draw[constr, draw=muted] {P((x, -size), dx)} -- {P((x, size), dx)};",
                rf"\node[below, lbl, muted, font=\footnotesize] at {P((x, -size), dx)} {{${x:g}$}};"]
    for y in ys:
        out += [rf"\draw[constr, draw=muted] {P((-size, y), dx)} -- {P((size, y), dx)};",
                rf"\node[left, lbl, muted, font=\footnotesize] at {P((-size, y), dx)} {{${y:g}$}};"]
    return out


def vec(p, q, col="ink", dx=0.0, opt=""):
    return rf"\draw[vec, {col}{', ' + opt if opt else ''}] {P(p, dx)} -- {P(q, dx)};"


def seg(p, q, opt="constr", dx=0.0):
    return rf"\draw[{opt}] {P(p, dx)} -- {P(q, dx)};"


def lab(p, text, pos, col="ink", dx=0.0):
    return rf"\node[{pos}, lbl, {col}] at {P(p, dx)} {{{text}}};"


def side(p, q, text, d=0.35, s=1, col="ink", dx=0.0, f=0.5):
    """Label beside the segment pq at the fraction f, d units to its left (s=1) or right (s=-1)."""
    ux, uy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(ux, uy)
    x = p[0] + f * ux - s * d * uy / n
    y = p[1] + f * uy + s * d * ux / n
    return rf"\node[{col}] at {P((x, y), dx)} {{{text}}};"


def dot(p, col="ink", dx=0.0, r=1.6):
    return rf"\fill[{col}] {P(p, dx)} circle ({r}pt);"


def panelcap(x, y, text):
    return rf"\node[panelcap] at {P((x, y))} {{{text}}};"


def curve(f, a, b, n=200, opt="curve", dx=0.0):
    """The graph of the function f on [a, b], as a polyline of n pieces."""
    pts = " ".join(P((a + (b - a) * k / n, f(a + (b - a) * k / n)), dx) for k in range(n + 1))
    return rf"\draw[{opt}] plot coordinates {{{pts}}};"


def path(points, opt, dx=0.0, closed=True):
    return rf"\draw[{opt}] " + " -- ".join(P(p, dx) for p in points) + (" -- cycle;" if closed else ";")


def circ(c, r, opt="curve", dx=0.0):
    return rf"\draw[{opt}] {P(c, dx)} circle ({r * S:.3f});"


def add(p, q):
    return (p[0] + q[0], p[1] + q[1])


def sub(p, q):
    return (p[0] - q[0], p[1] - q[1])


def mul(t, p):
    return (t * p[0], t * p[1])


def close(p, q, eps=1e-9):
    return math.dist(p, q) < eps


def unit(p):
    n = math.hypot(p[0], p[1])
    return (p[0] / n, p[1] / n)


def inner(p, q):
    return p[0] * q[0] + p[1] * q[1]


def pt(z):
    """The point of the complex number z."""
    return (z.real, z.imag)


def rangle(v, a, b, r=0.28, dx=0.0):
    """Right-angle mark at v between the directions to the points a and b, with sides r units long."""
    ua, ub = unit(sub(a, v)), unit(sub(b, v))
    p1, p3 = add(v, mul(r, ua)), add(v, mul(r, ub))
    return rf"\draw[constr, draw=ink!70] {P(p1, dx)} -- {P(add(p1, mul(r, ub)), dx)} -- {P(p3, dx)};"


def arc(v, a, b, r=0.6, dx=0.0, col="ink!70", text=None, d=0.32, opt="constr"):
    """Arc at v from the direction to a counterclockwise to the direction to b, with an optional label."""
    t0 = math.degrees(math.atan2(a[1] - v[1], a[0] - v[0]))
    t1 = math.degrees(math.atan2(b[1] - v[1], b[0] - v[0]))
    if t1 < t0:
        t1 += 360
    st = add(v, (r * math.cos(math.radians(t0)), r * math.sin(math.radians(t0))))
    out = rf"\draw[{opt}, draw={col}] {P(st, dx)} arc ({t0:.2f}:{t1:.2f}:{r * S:.3f});"
    if text:
        tm = math.radians((t0 + t1) / 2)
        out += "\n" + rf"\node[{col.split('!')[0]}] at {P(add(v, ((r + d) * math.cos(tm), (r + d) * math.sin(tm))), dx)} {{{text}}};"
    return out

S = 0.6


ALT = ("Left, (a), z and iz: the arrow z equals a plus bi, a to the right and b up, and the arrow iz equals minus "
       "b plus ai, b to the left and a up, make a right angle at 0. Right, (b), four quarter turns: a small tinted "
       "house H stands upright, and curved arrows lead counterclockwise about 0 to iH, to minus H upside down, to "
       "minus iH and back to H.")


@figure("s23-plane-turn", alt=ALT)
def tikz(_canvas) -> str:
    O = (0, 0)
    out = [STYLE]
    z = 3 + 1j
    w = 1j * z
    assert w == -1 + 3j and abs(z) == abs(w) and inner(pt(z), pt(w)) == 0
    out += [grid(-2, -1, 4, 4)] + axes(-2, -1, 4.4, 4.4, names=None)
    out += [seg(pt(z), (3, 0), "constr, dashed"), seg(pt(w), (0, 3), "constr, dashed")]
    out += [lab((3, 0), "$a$", "below", "muted"), lab((0, 3), "$a$", "right", "muted"),
            lab((-1, 0), "$-b$", "below", "muted"), lab((0, 1), "$b$", "right", "muted")]
    out.append(seg(pt(w), (-1, 0), "constr, dashed"))
    out.append(seg(pt(z), (0, 1), "constr, dashed"))
    out += [vec(O, pt(z)), vec(O, pt(w), "accent"), rangle(O, pt(z), pt(w), 0.35)]
    out += [lab(pt(z), "$z = a + bi$", "right"), lab(pt(w), "$iz = -b + ai$", "left", "accent")]
    out.append(lab(O, "$0$", "below left", "muted"))
    out.append(panelcap(1.0, -1.3, r"(a) $z$ and $iz$"))
    dx = 10.0
    house = [1 + 0.5j, 2.5 + 0.5j, 2.5 + 1.5j, 1.75 + 2.2j, 1 + 1.5j]
    copies = [[(1j ** k) * h for h in house] for k in range(5)]
    assert all(math.isclose(abs(copies[4][j] - house[j]), 0, abs_tol=1e-12) for j in range(5))
    out += [grid(-3, -3, 3, 3, dx)] + axes(-3.3, -3.3, 3.4, 3.4, dx, None)
    for k in range(4):
        opt = "curve, line width=0.8pt, fill=accent!12, draw=accent" if k == 0 else "curve, line width=0.8pt, draw=ink"
        out.append(path([pt(h) for h in copies[k]], opt, dx))
    for k in range(4):
        st, en = 90 * k + 50, 90 * k + 100
        R = 2.85
        p0 = (R * math.cos(math.radians(st)), R * math.sin(math.radians(st)))
        out.append(rf"\draw[vec, accent, line width=0.6pt] {P(p0, dx)} arc ({st}:{en}:{R * S:.3f});")
    names = ["$H$", "$iH$", "$-H$", "$-iH$"]
    for k in range(4):
        c = (1j ** k) * (1.75 + 1.05j)
        out.append(lab(pt(c), names[k], "", "accent" if k == 0 else "ink", dx))
    out.append(panelcap(dx, -3.5, r"(b) four quarter turns"))
    return "\n".join(out)
