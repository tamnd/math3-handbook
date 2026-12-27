"""S23, Chapter 8, fig:polar-form-convert (02-polar-form.md, exa:polar-convert).

The number z = -sqrt 3 + i in polar form: r = |z| = 2 and theta = arg z = 5 pi/6, so
z = 2(cos 5pi/6 + i sin 5pi/6). The legs sqrt 3 and 1 of the right triangle give the reference angle pi/6.
Method: r = hypot(a, b); the script checks the polar form against z and the reference angle atan(1/sqrt 3).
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

S = 1.0


ALT = ("An arrow of length r equals 2 from 0 to z equals minus the square root of 3 plus i, on a dashed half "
       "circle of radius 2. The angle from the positive real axis to the arrow is 5 pi over 6. Between the arrow "
       "and the negative real axis lies a tinted right triangle with the sides square root of 3 and 1 and the "
       "angle pi over 6 at 0.")


@figure("s23-polar-form-convert", alt=ALT)
def tikz(_canvas) -> str:
    a, b = -math.sqrt(3), 1.0
    z = complex(a, b)
    r, t = abs(z), cmath.phase(z)
    assert close(r, 2) and close(t, 5 * math.pi / 6) and close(polar(r, t), z)
    assert close(math.atan(1 / math.sqrt(3)), math.pi / 6)
    out = [STYLE] + axes(-2.4, 1.2, -0.5, 1.6)
    out += [arc(0, 2, 0.0, math.pi, col="muted", arrow=False, opt="dashed"),
            fillpath([0, a, z], "fill=accent!12"),
            seg(a, z, "constr, draw=ink!70"), vec(0, z, "accent"), dot(z, "accent"),
            lab(z, r"$z = -\sqrt{3} + i$", "above left", "accent"),
            at(complex(a + 0.15, 0.6), r"$1$"), lab(complex(a / 2, 0), r"$\sqrt{3}$", "below"),
            at(polar(1.0, 5 * math.pi / 6) + polar(0.32, math.pi / 3), r"$r = 2$", "accent"),
            arc(0, 0.42, 0, t, col="accent", text=r"$\tfrac{5\pi}{6}$", d=0.3),
            arc(0, 1.05, math.pi, t, col="ink!70", arrow=False),
            at(polar(1.32, math.pi - math.pi / 12), r"$\tfrac{\pi}{6}$"),
            lab(0, r"$0$", "below left"), lab(2, r"$2$", "below")]
    return "\n".join(out)
