"""S23, Chapter 6, fig:cx-cubic-line (01-cubic-puzzle.md, ex:cx-cardano-works and ex:cx-bombelli).

The cubic y = x^3 and the line y = px + q for (a) p = 6, q = 9 and (b) p = 15, q = 4. Method: the real
solutions of x^3 = px + q are the x of the points where the graphs meet. The script counts them by sign changes
of x^3 - px - q on a fine grid and checks the sign of q^2/4 - p^3/27 (12.25 > 0 with one point, -121 < 0
with three). The y values are drawn at 1/6 of their size in (a) and at 1/14 in (b).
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

S = 0.45
SHIFT = 12.0
H = 6.0  # half height of each panel, in drawing units


def meetings(p, q):
    xs = [-6 + k * 0.001 for k in range(12001)]
    g = [x ** 3 - p * x - q for x in xs]
    return [xs[k] for k in range(len(xs) - 1) if g[k] == 0 or g[k] * g[k + 1] < 0]


ALT = ("Two graphs with the curve y equals x cubed and a line. Left, (a), x cubed equals 6x plus 9: the line y "
       "equals 6x plus 9 meets the curve at one point, at x equal to 3. Right, (b), x cubed equals 15x plus 4: the "
       "line y equals 15x plus 4 meets the curve at three points, one of them at x equal to 4, the other two at "
       "negative x.")


@figure("s23-cx-cubic-line", alt=ALT)
def tikz(_canvas) -> str:
    cases = [(6, 9, -3.4, 3.6, 6.0, [3.0]), (15, 4, -4.6, 4.8, 14.0, [-2 - math.sqrt(3), -2 + math.sqrt(3), 4.0])]
    m1, m2 = meetings(6, 9), meetings(15, 4)
    assert len(m1) == 1 and abs(m1[0] - 3) < 1e-2
    assert len(m2) == 3 and all(abs(a - b) < 1e-2 for a, b in zip(m2, cases[1][5]))
    assert all(abs(x ** 3 - 15 * x - 4) < 1e-9 for x in cases[1][5])
    assert 9 ** 2 / 4 - 6 ** 3 / 27 == 12.25 and 4 ** 2 / 4 - 15 ** 3 / 27 == -121
    out = [STYLE]
    for k, (p, q, a, b, ys, roots) in enumerate(cases):
        dx = k * SHIFT
        out += axes(a - 0.4, -H - 0.2, b + 0.6, H + 0.4, dx, names=None)
        out += [r"\begin{scope}", rf"\clip {P((a - 0.4, -H), dx)} rectangle {P((b + 0.6, H), dx)};"]
        out.append(curve(lambda x, ys=ys: x ** 3 / ys, a, b, opt="curve, ink", dx=dx))
        out.append(curve(lambda x, p=p, q=q, ys=ys: (p * x + q) / ys, a, b, n=2, opt="line width=0.8pt, muted", dx=dx))
        out.append(r"\end{scope}")
        for x in roots:
            out += [dot((x, x ** 3 / ys), "accent", dx, r=2.2), seg((x, 0), (x, x ** 3 / ys), "constr, dashed", dx)]
        xl = (H * ys - q) / p  # where the line leaves the panel at the top
        if xl > b:
            xl = b
        out += [lab((xl, (p * xl + q) / ys), rf"$y = {p}x + {q}$", "right", "muted", dx),
                lab((-(H * ys) ** (1 / 3), -H), r"$y = x^3$", "left", dx=dx)]
    out += [lab((3, 0), "$3$", "below right", "accent", 0), lab((4, 0), "$4$", "below right", "accent", SHIFT)]
    out += [panelcap(0, -H - 0.4, r"(a) $x^3 = 6x + 9$"), panelcap(SHIFT, -H - 0.4, r"(b) $x^3 = 15x + 4$")]
    return "\n".join(out)
