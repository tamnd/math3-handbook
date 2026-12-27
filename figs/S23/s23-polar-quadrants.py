"""S23, Chapter 8, fig:polar-quadrants (01-argument.md, exa:polar-four-quadrants).

The four numbers 2 + 2i, -2 + 2i, -2 - 2i and 2 - 2i with their principal arguments pi/4, 3 pi/4, -3 pi/4 and
-pi/4. The negative real axis, where the principal argument jumps from pi to -pi, is drawn in the accent colour.
Method: cmath.phase is the principal argument in (-pi, pi]; the script checks the four values.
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

S = 0.72


ALT = ("Four arrows of the same length from 0, one into each quarter of the complex plane: 2 plus 2i with the "
       "angle pi over 4, minus 2 plus 2i with 3 pi over 4, minus 2 minus 2i with minus 3 pi over 4, and 2 minus 2i "
       "with minus pi over 4. The angles above the real axis turn counterclockwise, those below clockwise. The "
       "negative real axis is thick and marked: the argument of z equals pi.")


@figure("s23-polar-quadrants", alt=ALT)
def tikz(_canvas) -> str:
    pts = [2 + 2j, -2 + 2j, -2 - 2j, 2 - 2j]
    args = [math.pi / 4, 3 * math.pi / 4, -3 * math.pi / 4, -math.pi / 4]
    texts = [r"$\tfrac{\pi}{4}$", r"$\tfrac{3\pi}{4}$", r"$-\tfrac{3\pi}{4}$", r"$-\tfrac{\pi}{4}$"]
    names = [r"$2 + 2i$", r"$-2 + 2i$", r"$-2 - 2i$", r"$2 - 2i$"]
    poss = ["above right", "above left", "below left", "below right"]
    radii = [1.45, 0.6, 0.9, 1.45]
    for z, t in zip(pts, args):
        assert close(cmath.phase(z), t)
    out = [STYLE] + axes(-3.0, 3.0, -2.9, 2.9)
    out += [seg(0, -2.9, "line width=1.2pt, accent"),
            lab(-2.55, r"$\arg z = \pi$", "above", "accent")]
    spots = [1.77 * cmath.exp(1j * math.pi / 8), 1.1 * cmath.exp(1j * math.radians(112)),
             1.4 * cmath.exp(-1j * math.radians(110)), 1.9 * cmath.exp(-1j * math.pi / 8)]
    for z, t, tx, nm, ps, r, w in zip(pts, args, texts, names, poss, radii, spots):
        out += [vec(0, z), dot(z), lab(z, nm, ps), arc(0, r, 0, t, col="accent"), at(w, tx, "accent")]
    return "\n".join(out)
