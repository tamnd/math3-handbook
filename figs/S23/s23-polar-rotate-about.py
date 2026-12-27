"""S23, Chapter 8, fig:polar-rotate-about (04-rotations.md, prop:polar-rotate-about).

The turn through pi/2 about the centre c = 3 + 2i, applied to z = 5 + 3i, in three panels: (a) move c to 0, so
z - c = 2 + i; (b) turn about 0, so i(z - c) = -1 + 2i; (c) move 0 back to c, so the image is c + i(z - c) = 2 + 4i.
Method: the script checks the three steps and that the image is as far from c as z is.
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
SHIFT = 7.4


ALT = ("Three panels in the complex plane. (a), move c to 0: the arrow from c to z is moved to 0 and ends at z "
       "minus c. (b), turn about 0: this arrow turns through pi over 2 to i times the bracket z minus c. (c), move "
       "0 back to c: the turned arrow starts at c and ends at c plus i times the bracket z minus c, at a right "
       "angle to the arrow from c to z.")


@figure("s23-polar-rotate-about", alt=ALT)
def tikz(_canvas) -> str:
    c, z = 3 + 2j, 5 + 3j
    m = z - c
    t = 1j * m
    img = c + t
    assert m == 2 + 1j and t == -1 + 2j and img == 2 + 4j and close(abs(img - c), abs(z - c))
    out = [STYLE]
    for k in range(3):
        dx = k * SHIFT
        out += axes(-1.6, 5.8, -0.5, 4.7, dx=dx, names=(k == 0))
        out += [lab(0, r"$0$", "below left", dx=dx)]
    # (a) move c to 0
    out += [dot(c, "muted"), dot(z, "muted"), lab(c, r"$c$", "below right", "muted"), lab(z, r"$z$", "right", "muted"),
            vec(c, z, "muted"), seg(c, 0, "constr, dashed, -{Stealth[length=4pt]}"),
            vec(0, m), dot(m), lab(m, r"$z - c$", "below right")]
    # (b) turn about 0
    dx = SHIFT
    out += [vec(0, m, "muted", dx), lab(m, r"$z - c$", "right", "muted", dx), vec(0, t, "accent", dx),
            dot(t, "accent", dx), lab(t, r"$i(z - c)$", "above", "accent", dx),
            arc(0, 1.2, cmath.phase(m), cmath.phase(t), col="accent", dx=dx),
            at(polar(1.8, (cmath.phase(m) + cmath.phase(t)) / 2), r"$\tfrac{\pi}{2}$", "accent", dx)]
    # (c) move back
    dx = 2 * SHIFT
    out += [vec(0, t, "muted", dx), seg(0, c, "constr, dashed, -{Stealth[length=4pt]}", dx),
            vec(c, z, "muted", dx), dot(z, "muted", dx), lab(z, r"$z$", "right", "muted", dx),
            vec(c, img, "accent", dx), dot(c, dx=dx), dot(img, "accent", dx), lab(c, r"$c$", "below right", dx=dx),
            lab(img, r"$c + i(z - c)$", "above", "accent", dx)]
    out += [panelcap(2.0, -0.6, r"(a) move $c$ to $0$"),
            panelcap(2.0 + SHIFT, -0.6, r"(b) turn about $0$"),
            panelcap(2.0 + 2 * SHIFT, -0.6, r"(c) move $0$ back to $c$")]
    return "\n".join(out)
