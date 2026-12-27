"""S23, Chapter 9, fig:moivre-unit-circle-exp (04-exponential-form.md, def:moivre-exp-i-theta).

The point e^{i theta} = cos theta + i sin theta on the unit circle for theta = 55 deg, with its legs cos theta and
sin theta, and its mirror image e^{-i theta} = cos theta - i sin theta. Method: cmath.exp; the script checks both
points against cos and sin and that e^{i theta} e^{-i theta} = 1.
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

S = 2.0


ALT = ("A dashed unit circle in the complex plane. An arrow at the angle theta goes from 0 to the point e to the "
       "power i theta equals cosine theta plus i sine theta. A vertical segment sine theta goes down from this "
       "point to the real axis, where cosine theta is marked. A grey arrow goes to the mirror image below the "
       "axis, e to the power minus i theta.")


@figure("s23-moivre-unit-circle-exp", alt=ALT)
def tikz(_canvas) -> str:
    t = math.radians(55)
    e, f = cmath.exp(1j * t), cmath.exp(-1j * t)
    assert close(e, polar(1, t)) and close(f, e.conjugate()) and close(e * f, 1)
    c, s = e.real, e.imag
    out = [STYLE] + axes(-1.3, 1.45, -1.2, 1.3)
    out += [circle(0, 1, opt="constr, dashed"), vec(0, e, "accent"), vec(0, f, "muted"),
            seg(c, e, "constr, draw=ink!70"), seg(c, f, "constr, dashed"),
            dot(e, "accent"), dot(f, "muted"),
            lab(e, r"$e^{i\theta} = \cos\theta + i\sin\theta$", "above right", "accent"),
            lab(f, r"$e^{-i\theta}$", "below right", "muted"),
            lab(complex(c / 2, 0), r"$\cos\theta$", "below"), lab(complex(c, s / 2), r"$\sin\theta$", "right"),
            arc(0, 0.28, 0, t, arrow=False, text=r"$\theta$", d=0.13), lab(1, r"$1$", "below right"),
            lab(0, r"$0$", "below left")]
    return "\n".join(out)
