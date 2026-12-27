"""S23, Chapter 8, fig:polar-argument (01-argument.md, def:polar-argument).

One complex number z = -1 + sqrt(3) i, with |z| = 2, and three of its arguments: (a) 2 pi/3, (b) 2 pi/3 + 2 pi,
(c) 2 pi/3 - 2 pi = -4 pi/3. Method: the turning arcs are drawn as slowly growing spirals so that a full turn
can be seen; the script checks that cos and sin of each angle give z/|z|.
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

S = 0.62
SHIFT = 5.4


def spiral(t1, r0, r1, dx):
    pts = [polar(r0 + (r1 - r0) * k / 120, t1 * k / 120) for k in range(121)]
    return path(pts, "constr, draw=accent, line width=0.6pt, -{Stealth[length=4pt]}", dx)


ALT = ("Three panels with the same arrow to a point z on a dashed circle, up to the left. (a), theta equals 2 pi "
       "over 3: the turn goes straight to z, counterclockwise. (b), theta equals 2 pi over 3 plus 2 pi: the turn "
       "goes once more around 0 before it stops at z. (c), theta equals minus 4 pi over 3: the turn goes clockwise "
       "to z.")


@figure("s23-polar-argument", alt=ALT)
def tikz(_canvas) -> str:
    z = complex(-1, math.sqrt(3))
    angles = [2 * math.pi / 3, 2 * math.pi / 3 + 2 * math.pi, 2 * math.pi / 3 - 2 * math.pi]
    for t in angles:
        assert close(polar(2, t), z)
    assert close(abs(z), 2)
    names = [r"$\theta = \tfrac{2\pi}{3}$", r"$\theta = \tfrac{2\pi}{3} + 2\pi$", r"$\theta = -\tfrac{4\pi}{3}$"]
    out = [STYLE]
    for k, t in enumerate(angles):
        dx = k * SHIFT
        out += axes(-2.4, 2.4, -2.3, 2.4, dx=dx, names=(k == 0))
        out += [circle(0, 2, dx, "constr, dashed"), vec(0, z, dx=dx), dot(z, dx=dx),
                lab(z, r"$z$", "above left", dx=dx)]
        if k == 0:
            out.append(arc(0, 0.6, 0, t, col="accent", dx=dx))
        else:
            out.append(spiral(t, 0.35, 0.95, dx))
        out.append(panelcap(dx, -2.5, f"({'abc'[k]}) " + names[k]))
    return "\n".join(out)
