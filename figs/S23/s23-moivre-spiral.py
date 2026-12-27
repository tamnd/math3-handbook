"""S23, Chapter 9, fig:moivre-spiral (01-powers.md, rem:moivre-spiral).

The powers z^n, n = 0, 1, ..., 12, for z = r(cos 30 deg + i sin 30 deg) with (a) r = 1.1, (b) r = 1 and
(c) r = 0.9. The points spiral out, stay on the unit circle, or spiral in. Method: De Moivre's formula
z^n = r^n (cos 30n deg + i sin 30n deg); the script checks it against repeated multiplication.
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

S = 0.55
SHIFT = 6.6


ALT = ("Three complex planes with a dashed unit circle and a chain of 13 dots that starts at 1, goes on to z and "
       "turns once around the origin. (a), the modulus of z is 1.1: the chain moves outwards. (b), the modulus of "
       "z is 1: the dots stay on the circle, and the last one is again 1. (c), the modulus of z is 0.9: the chain "
       "moves inwards.")


@figure("s23-moivre-spiral", alt=ALT)
def tikz(_canvas) -> str:
    t = math.radians(30)
    out = [STYLE]
    for k, r in enumerate([1.1, 1.0, 0.9]):
        dx = k * SHIFT
        z = polar(r, t)
        pts = [z ** n for n in range(13)]
        for n, p in enumerate(pts):
            assert close(p, polar(r ** n, n * t), 1e-9)
        out += axes(-2.3, 3.8, -2.7, 1.9, dx=dx, names=(k == 0))
        out += [circle(0, 1, dx, "constr, dashed"), path(pts, "line width=0.8pt, accent", dx)]
        out += [dot(p, "accent", dx, 1.4) for p in pts]
        out += [lab(pts[0], r"$1$", "below right", dx=dx), lab(pts[1], r"$z$", "right", "accent", dx)]
    out += [panelcap(0.6, -2.8, r"(a) $|z| = 1.1$"), panelcap(0.6 + SHIFT, -2.8, r"(b) $|z| = 1$"),
            panelcap(0.6 + 2 * SHIFT, -2.8, r"(c) $|z| = 0.9$")]
    return "\n".join(out)
