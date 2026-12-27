"""S23, Chapter 8, fig:polar-arctan (01-argument.md, pit:polar-arg-range).

The numbers 1 + i and -1 - i lie on one line through 0, so b/a = 1 for both, and arctan(b/a) = pi/4 for both.
The principal argument of -1 - i is -3 pi/4, not pi/4. Method: the script checks cmath.phase against
math.atan(b/a) and the correction -pi for a < 0 and b < 0.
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

S = 0.95


ALT = ("A complex plane with a dashed line of slope b over a equals 1 through 0. Two arrows lie on it: one to 1 "
       "plus i with the angle pi over 4, and one the opposite way to minus 1 minus i with the angle minus 3 pi "
       "over 4, turned clockwise.")


@figure("s23-polar-arctan", alt=ALT)
def tikz(_canvas) -> str:
    z1, z2 = 1 + 1j, -1 - 1j
    assert close(math.atan(z1.imag / z1.real), math.pi / 4) and close(math.atan(z2.imag / z2.real), math.pi / 4)
    assert close(cmath.phase(z1), math.pi / 4) and close(cmath.phase(z2), -3 * math.pi / 4)
    assert close(cmath.phase(z2), math.atan(z2.imag / z2.real) - math.pi)
    out = [STYLE] + axes(-2.0, 2.0, -1.9, 1.9, ticks=(-1, 1))
    out += [seg(-1.75 - 1.75j, 1.75 + 1.75j, "constr, dashed"),
            lab(1.75 + 1.75j, r"slope $\tfrac{b}{a} = 1$", "right", "muted"),
            vec(0, z1), vec(0, z2, "accent"), dot(z1), dot(z2, "accent"),
            lab(z1, r"$1 + i$", "right"), lab(z2, r"$-1 - i$", "above left", "accent"),
            arc(0, 0.45, 0, math.pi / 4, text=r"$\tfrac{\pi}{4}$", d=0.28),
            arc(0, 0.8, 0, -3 * math.pi / 4, col="accent", text=r"$-\tfrac{3\pi}{4}$", d=0.38)]
    return "\n".join(out)
