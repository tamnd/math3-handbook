"""S23, Chapter 9, fig:moivre-triple-angle (02-multiple-angles.md, exa:moivre-cos20).

The graph of y = 4x^3 - 3x for -1 <= x <= 1, with the line y = 1/2. Since cos 3 theta = 4 cos^3 theta - 3 cos theta,
the line meets the graph where x = cos theta and cos 3 theta = 1/2, that is at x = cos 20 deg, cos 100 deg and
cos 140 deg. Method: the script checks 4x^3 - 3x = 1/2 at the three values and draws the cubic.
"""
import cmath
import math

from mhb.figlib import figure  # noqa: E402

# The look of the S23 figures until mhb.figlib lands: vectors 0.8 pt, construction 0.4 pt, curves 1.2 pt,
# one accent colour with a light tint for regions, grey (muted) for construction, ink for the rest.
STYLE = (r"\tikzset{vec/.style={-{Stealth[length=6pt,width=4.6pt]}, line width=0.8pt},"
         r" constr/.style={draw=muted, line width=0.4pt}, curve/.style={line width=1.2pt},"
         r" lbl/.style={inner sep=1.8pt}, panelcap/.style={font=\small, anchor=north}}")

S = 0.8  # cm for one unit of the complex plane


def P(z, dx=0.0):
    """TikZ point for the complex number z, moved dx units to the right (for panels)."""
    return f"({(z.real + dx) * S:.3f},{z.imag * S:.3f})"


def axes(x0, x1, y0, y1, dx=0.0, names=True, ticks=()):
    """The real and the imaginary axis, with optional ticks at the given integers on both axes."""
    out = [rf"\draw[constr, -{{Stealth[length=4pt]}}] {P(complex(x0, 0), dx)} -- {P(complex(x1, 0), dx)};",
           rf"\draw[constr, -{{Stealth[length=4pt]}}] {P(complex(0, y0), dx)} -- {P(complex(0, y1), dx)};"]
    for t in ticks:
        if x0 < t < x1 and t != 0:
            out.append(rf"\draw[constr] {P(complex(t, -0.08), dx)} -- {P(complex(t, 0.08), dx)};")
        if y0 < t < y1 and t != 0:
            out.append(rf"\draw[constr] {P(complex(-0.08, t), dx)} -- {P(complex(0.08, t), dx)};")
    if names:
        out += [rf"\node[below, lbl, muted] at {P(complex(x1, 0), dx)} {{$\operatorname{{Re}}$}};",
                rf"\node[left, lbl, muted] at {P(complex(0, y1), dx)} {{$\operatorname{{Im}}$}};"]
    return out


def circle(c, r, dx=0.0, opt="constr"):
    return rf"\draw[{opt}] {P(c, dx)} circle ({r * S:.3f});"


def vec(a, b, col="ink", dx=0.0, opt=""):
    return rf"\draw[vec, {col}{', ' + opt if opt else ''}] {P(a, dx)} -- {P(b, dx)};"


def seg(a, b, opt="constr", dx=0.0):
    return rf"\draw[{opt}] {P(a, dx)} -- {P(b, dx)};"


def path(zs, opt="curve", dx=0.0, cycle=False):
    return rf"\draw[{opt}] " + " -- ".join(P(z, dx) for z in zs) + (" -- cycle;" if cycle else ";")


def fillpath(zs, opt="fill=accent!15", dx=0.0):
    return rf"\fill[{opt}] " + " -- ".join(P(z, dx) for z in zs) + " -- cycle;"


def lab(z, text, pos, col="ink", dx=0.0):
    return rf"\node[{pos}, lbl, {col}] at {P(z, dx)} {{{text}}};"


def at(z, text, col="ink", dx=0.0):
    return rf"\node[{col}] at {P(z, dx)} {{{text}}};"


def dot(z, col="ink", dx=0.0, r=1.7):
    return rf"\fill[{col}] {P(z, dx)} circle ({r}pt);"


def arc(c, r, t0, t1, col="ink!70", dx=0.0, arrow=True, opt="", text=None, d=0.3):
    """Arc about c of radius r from the angle t0 to t1 (radians, either way round), with an arrow at its end
    and an optional label just outside its middle."""
    st = c + r * cmath.exp(1j * t0)
    tip = ", -{Stealth[length=4pt]}" if arrow else ""
    out = (rf"\draw[constr, draw={col}{tip}{', ' + opt if opt else ''}] {P(st, dx)} arc "
           rf"({math.degrees(t0):.2f}:{math.degrees(t1):.2f}:{r * S:.3f});")
    if text:
        tm = (t0 + t1) / 2
        out += "\n" + at(c + (r + d) * cmath.exp(1j * tm), text, col.split("!")[0], dx)
    return out


def panelcap(x, y, text):
    return rf"\node[panelcap] at {P(complex(x, y))} {{{text}}};"


def close(a, b, eps=1e-9):
    return abs(a - b) < eps


def polar(r, t):
    """The complex number r(cos t + i sin t), computed from the definition."""
    return complex(r * math.cos(t), r * math.sin(t))

S = 2.5
SY = 1.4


def Q(x, y):
    return complex(x, y * SY / S)


ALT = ("The graph of y equals 4 x cubed minus 3x for x from minus 1 to 1 and the horizontal line y equals one "
       "half. They meet at three marked points with the x values cosine of 140 degrees and cosine of 100 degrees, "
       "both negative, and cosine of 20 degrees, close to 1.")


@figure("s23-moivre-triple-angle", alt=ALT)
def tikz(_canvas) -> str:
    xs = [math.cos(math.radians(d)) for d in (20, 100, 140)]
    for x in xs:
        assert close(4 * x ** 3 - 3 * x, 0.5)
    for d in range(0, 181, 5):
        th = math.radians(d)
        assert close(math.cos(3 * th), 4 * math.cos(th) ** 3 - 3 * math.cos(th))
    curve = [Q(x, 4 * x ** 3 - 3 * x) for x in [-1 + k / 100 for k in range(201)]]
    out = [STYLE, rf"\draw[constr, -{{Stealth[length=4pt]}}] {P(Q(-1.25, 0))} -- {P(Q(1.3, 0))};",
           rf"\draw[constr, -{{Stealth[length=4pt]}}] {P(Q(0, -1.25))} -- {P(Q(0, 1.35))};",
           lab(Q(1.3, 0), r"$x$", "above", "muted"), lab(Q(0, 1.35), r"$y$", "left", "muted"),
           seg(Q(-1, 0.06), Q(-1, -0.06)), seg(Q(1, 0.06), Q(1, -0.06)),
           lab(Q(-1, 0), r"$-1$", "above left", "muted"), lab(Q(1, 0), r"$1$", "above right", "muted"),
           path(curve, "curve"), seg(Q(-1.2, 0.5), Q(1.2, 0.5), "constr, draw=accent, line width=0.6pt"),
           lab(Q(1.2, 0.5), r"$y = \tfrac{1}{2}$", "right", "accent"),
           lab(Q(0.7, 4 * 0.7 ** 3 - 2.1), r"$y = 4x^3 - 3x$", "below right")]
    names = [r"$\cos 20^\circ$", r"$\cos 100^\circ$", r"$\cos 140^\circ$"]
    # each name where the curve does not cross it: at the foot, on the side where the curve is above the axis,
    # or (for cos 140) above left of the point, where the curve is to the right
    for x, nm, y, side in zip(xs, names, (0, 0, 0.5), ("below right", "below left", "above left")):
        out += [seg(Q(x, 0), Q(x, 0.5), "constr, dashed"), dot(Q(x, 0.5), "accent"),
                lab(Q(x, y), nm, side, "accent")]
    return "\n".join(out)
