"""S23, Chapter 2, fig:coord-angle (03-length.md, ex:coord-two-forces).

Forces of 10 N at 30 degrees and 8 N at 120 degrees, their components and their sum. Method: (r cos t, r sin t);
the script checks the sum against the length sqrt(164), since the two directions are 90 degrees apart.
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


def axes(x0, y0, x1, y1, dx=0.0, names=True):
    out = [rf"\draw[constr, draw=muted, -{{Stealth[length=4pt]}}] {P((x0, 0), dx)} -- {P((x1, 0), dx)};",
           rf"\draw[constr, draw=muted, -{{Stealth[length=4pt]}}] {P((0, y0), dx)} -- {P((0, y1), dx)};"]
    if names:
        out += [rf"\node[below, lbl, muted] at {P((x1, 0), dx)} {{$x$}};",
                rf"\node[left, lbl, muted] at {P((0, y1), dx)} {{$y$}};"]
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


def rangle(v, a, b, r=0.28, dx=0.0):
    """Right-angle mark at v between the directions to the points a and b, with sides r units long."""
    ua, ub = unit(sub(a, v)), unit(sub(b, v))
    p1, p3 = add(v, mul(r, ua)), add(v, mul(r, ub))
    return rf"\draw[constr, draw=ink!70] {P(p1, dx)} -- {P(add(p1, mul(r, ub)), dx)} -- {P(p3, dx)};"


def arc(v, a, b, r=0.6, dx=0.0, col="ink!70", text=None, d=0.32):
    """Arc at v from the direction to a counterclockwise to the direction to b, with an optional label."""
    t0 = math.degrees(math.atan2(a[1] - v[1], a[0] - v[0]))
    t1 = math.degrees(math.atan2(b[1] - v[1], b[0] - v[0]))
    if t1 < t0:
        t1 += 360
    st = add(v, (r * math.cos(math.radians(t0)), r * math.sin(math.radians(t0))))
    out = rf"\draw[constr, draw={col}] {P(st, dx)} arc ({t0:.2f}:{t1:.2f}:{r * S:.3f});"
    if text:
        tm = math.radians((t0 + t1) / 2)
        out += "\n" + rf"\node[{col.split('!')[0]}] at {P(add(v, ((r + d) * math.cos(tm), (r + d) * math.sin(tm))), dx)} {{{text}}};"
    return out

S = 0.32
F1 = (10 * math.cos(math.radians(30)), 10 * math.sin(math.radians(30)))
F2 = (8 * math.cos(math.radians(120)), 8 * math.sin(math.radians(120)))


ALT = ("Axes x and y with two force arrows from O: F1 at 30 degrees and F2 at 120 degrees to the x axis. Dashed "
       "lines complete the parallelogram, whose diagonal from O is the arrow F1 plus F2. Dotted lines go from the "
       "ends of F1 and F2 down to the x axis.")


@figure("s23-coord-angle", alt=ALT)
def tikz(_canvas) -> str:
    O = (0, 0)
    T = add(F1, F2)
    assert abs(math.hypot(*T) - math.sqrt(164)) < 1e-12
    assert abs(T[0] - 4.660) < 1e-3 and abs(T[1] - 11.928) < 1e-3
    out = [STYLE] + axes(-6, -1, 11, 13.5)
    out += [seg(F1, T, "constr, dashed"), seg(F2, T, "constr, dashed"),
            seg(F1, (F1[0], 0), "constr, dotted"), seg(F2, (F2[0], 0), "constr, dotted"),
            rf"\draw[constr] {P((2.2, 0))} arc (0:30:{2.2 * S:.3f});",
            rf"\draw[constr] {P((1.4, 0))} arc (0:120:{1.4 * S:.3f});",
            lab((2.4 * math.cos(math.radians(15)), 2.4 * math.sin(math.radians(15))), r"$30^\circ$", "right", "muted"),
            lab((1.5 * math.cos(math.radians(140)), 1.5 * math.sin(math.radians(140))), r"$120^\circ$", "left", "muted"),
            vec(O, F1), vec(O, F2), vec(O, T, "accent"),
            side(O, F1, r"$\mathbf{F}_1$", s=-1, d=0.9, f=0.6), side(O, F2, r"$\mathbf{F}_2$", s=1, d=0.9, f=0.6),
            lab(T, r"$\mathbf{F}_1 + \mathbf{F}_2$", "above", "accent"), lab(O, r"$O$", "below left")]
    return "\n".join(out)
