"""S23, Chapter 8, fig:polar-product (03-multiplication.md, thm:polar-product).

Multiplication as turn and stretch, for z = 1 + i and w = 1 + sqrt(3) i, with |z| = sqrt 2, arg z = pi/4,
|w| = 2 and arg w = pi/3. Panels: (a) z and w; (b) turn z through arg w = pi/3; (c) stretch the result by
|w| = 2, which gives zw = (1 - sqrt 3) + (1 + sqrt 3) i. Method: the script checks the turned and stretched
arrow against the product computed from the definition of multiplication.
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

S = 0.85
SHIFT = 4.4


ALT = ("Three panels. (a), z and w: arrows from 0 to z at the angle pi over 4 and to the longer w at the angle pi "
       "over 3. (b), turn through the argument of w: z turns through pi over 3 to the arrow marked turned z. (c), "
       "stretch by the modulus of w: the turned arrow becomes 2 times as long and ends at zw.")


@figure("s23-polar-product", alt=ALT)
def tikz(_canvas) -> str:
    z, w = 1 + 1j, complex(1, math.sqrt(3))
    rz, tz, rw, tw = abs(z), cmath.phase(z), abs(w), cmath.phase(w)
    assert close(rz, math.sqrt(2)) and close(tz, math.pi / 4) and close(rw, 2) and close(tw, math.pi / 3)
    turned = polar(rz, tz + tw)
    zw = rw * turned
    assert close(zw, z * w) and close(zw, complex(1 - math.sqrt(3), 1 + math.sqrt(3)))
    assert close(abs(zw), 2 * math.sqrt(2)) and close(cmath.phase(zw), 7 * math.pi / 12)
    out = [STYLE]
    for k in range(3):
        dx = k * SHIFT
        out += axes(-1.6, 2.2, -0.4, 3.0, dx=dx, names=(k == 0))
        out += [lab(0, r"$0$", "below left", dx=dx)]
    # (a)
    out += [vec(0, z), dot(z), lab(z, r"$z$", "right"), vec(0, w, "accent"), dot(w, "accent"),
            lab(w, r"$w$", "right", "accent"),
            arc(0, 0.5, 0, tz, text=r"$\tfrac{\pi}{4}$", d=0.25),
            arc(0, 1.0, 0, tw, col="accent"),
            at(polar(1.3, 0.28), r"$\tfrac{\pi}{3}$", "accent")]
    # (b)
    dx = SHIFT
    out += [vec(0, z, "muted", dx), dot(z, "muted", dx), lab(z, r"$z$", "right", "muted", dx),
            vec(0, turned, dx=dx), dot(turned, dx=dx), lab(turned, r"turned $z$", "left", dx=dx),
            arc(0, abs(z), tz, tz + tw, col="accent", dx=dx),
            at(polar(abs(z) + 0.38, tz + tw / 2), r"$\tfrac{\pi}{3}$", "accent", dx)]
    # (c)
    dx = 2 * SHIFT
    out += [seg(0, turned, "constr, draw=none", dx), vec(0, zw, "accent", dx), vec(0, turned, dx=dx),
            dot(turned, dx=dx), dot(zw, "accent", dx), lab(zw, r"$zw$", "left", "accent", dx),
            lab(turned, r"turned $z$", "left", dx=dx),
            at(polar(1.9, 7 * math.pi / 12) - 0.42, r"$\times 2$", "accent", dx)]
    out += [panelcap(0.3, -0.55, r"(a) $z$ and $w$"),
            panelcap(0.3 + SHIFT, -0.55, r"(b) turn through $\arg w$"),
            panelcap(0.3 + 2 * SHIFT, -0.55, r"(c) stretch by $|w|$")]
    return "\n".join(out)
