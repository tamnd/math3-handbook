"""S23, Chapter 8, fig:polar-opening (index.md, the opening figure).

A triangle T with corners 1, 2 and 2 + i, and its image (1 + i)T with corners 1 + i, 2 + 2i and 1 + 3i.
Method: multiply each corner by w = 1 + i; the script checks that every side is stretched by |w| = sqrt 2 and
turned by pi/4, so the image is T turned through pi/4 about 0 and stretched by sqrt 2.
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


ALT = ("Two triangles in the complex plane. The grey triangle T has the corners 1, 2 and 2 plus i. The larger "
       "coloured triangle, the bracket 1 plus i times T, has the corners 1 plus i, 2 plus 2i and 1 plus 3i. A "
       "curved arrow at 0 marks a turn through pi over 4 from the direction of 1 to the direction of 1 plus i.")


@figure("s23-polar-opening", alt=ALT)
def tikz(_canvas) -> str:
    w = 1 + 1j
    T = [1, 2, 2 + 1j]
    W = [w * z for z in T]
    assert W == [1 + 1j, 2 + 2j, 1 + 3j]
    for k in range(3):
        a, b = T[k], T[(k + 1) % 3]
        A, B = W[k], W[(k + 1) % 3]
        assert close(abs(B - A), math.sqrt(2) * abs(b - a))
        assert close(cmath.phase((B - A) / (b - a)), math.pi / 4)
    out = [STYLE] + axes(-0.6, 3.0, -0.5, 3.5, ticks=(1, 2, 3))
    out += [fillpath(T, "fill=muted!18"), path(T, "curve", cycle=True),
            fillpath(W, "fill=accent!15"), path(W, "curve, accent", cycle=True)]
    out += [seg(0, 2, "constr, dashed"), seg(0, 2 + 2j, "constr, dashed")]
    out += [dot(z) for z in T] + [dot(z, "accent") for z in W]
    out += [lab(1, r"$1$", "below=2pt"), lab(2, r"$2$", "below=2pt"), lab(2 + 1j, r"$2 + i$", "right"),
            lab(1 + 1j, r"$1 + i$", "right=2pt"), lab(2 + 2j, r"$2 + 2i$", "right", "accent"),
            lab(1 + 3j, r"$1 + 3i$", "above left", "accent"),
            at(1.67 + 0.33j, r"$T$"), at(2.35 + 3.0j, r"$(1 + i)T$", "accent"),
            arc(0, 0.7, 0, math.pi / 4, col="accent", text=r"$\tfrac{\pi}{4}$", d=0.28),
            lab(0, r"$0$", "below left")]
    return "\n".join(out)
