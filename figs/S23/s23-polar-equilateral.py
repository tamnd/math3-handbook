"""S23, Chapter 8, fig:polar-equilateral (04-rotations.md, exa:polar-equilateral).

Given a = 1 + i and b = 4 + 2i, the third corner of an equilateral triangle on ab is c = a + u(b - a) with
u = cos(pi/3) + i sin(pi/3), or c' = a + conj(u)(b - a) on the other side. Method: the script checks that all
sides of both triangles have length |b - a| = sqrt 10.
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

S = 0.82


ALT = ("A tinted equilateral triangle with the corners a, b and c in the complex plane. The angle at a from b to c "
       "is pi over 3, and c equals a plus u times the bracket b minus a. On the other side of ab dashed lines lead "
       "to a second corner c prime equals a plus u bar times the bracket b minus a.")


@figure("s23-polar-equilateral", alt=ALT)
def tikz(_canvas) -> str:
    a, b = 1 + 1j, 4 + 2j
    u = polar(1, math.pi / 3)
    c, c2 = a + u * (b - a), a + u.conjugate() * (b - a)
    L = math.sqrt(10)
    for p in (c, c2):
        assert close(abs(b - a), L) and close(abs(p - a), L) and close(abs(p - b), L)
    out = [STYLE] + axes(-0.5, 5.0, -1.5, 4.6)
    out += [fillpath([a, b, c], "fill=accent!15"), path([a, b, c], "curve, accent", cycle=True),
            path([a, b, c2], "constr, dashed", cycle=True)]
    out += [dot(a), dot(b), dot(c, "accent"), dot(c2, "muted")]
    out += [lab(a, r"$a$", "left"), lab(b, r"$b$", "right"),
            lab(c, r"$c = a + u(b - a)$", "above", "accent"),
            lab(c2, r"$c' = a + \overline{u}(b - a)$", "below", "muted"),
            arc(a, 0.75, cmath.phase(b - a), cmath.phase(c - a), col="accent", text=r"$\tfrac{\pi}{3}$", d=0.3)]
    return "\n".join(out)
