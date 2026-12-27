"""S23, Chapter 8, fig:polar-similar-triangles (03-multiplication.md, rem:polar-similar).

The triangle with corners 0, 1, w and the triangle with corners 0, z, zw are similar, for w = 1 + i and
z = 2 + i, so zw = 1 + 3i. Multiplication by z sends the first triangle onto the second. Method: the script
checks that the ratios of matching sides are all |z| = sqrt 5 and that both triangles have a right angle at
the corner 1 and the corner z.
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


ALT = ("Two triangles in the complex plane with a common corner 0. The small grey one has the corners 0, 1 and w. "
       "The larger coloured one has the corners 0, z and zw. Two equal angles at 0 are marked theta: one from the "
       "side to 1 to the side to z, and one from the side to w to the side to zw.")


@figure("s23-polar-similar-triangles", alt=ALT)
def tikz(_canvas) -> str:
    w, z = 1 + 1j, 2 + 1j
    zw = z * w
    assert zw == 1 + 3j
    A, B = [0, 1, w], [0, z, zw]
    for k in range(3):
        assert close(abs(B[(k + 1) % 3] - B[k]), math.sqrt(5) * abs(A[(k + 1) % 3] - A[k]))
    assert close(((w - 1) * (0 - 1).conjugate()).real, 0) and close(((zw - z) * (0 - z).conjugate()).real, 0)
    out = [STYLE] + axes(-0.5, 2.8, -0.4, 3.4)
    # the fills are opaque: both of them come first, then the outlines, so that each side is seen
    out += [fillpath(B, "fill=accent!15"), fillpath(A, "fill=muted!20"),
            path(B, "curve, accent", cycle=True), path(A, "curve", cycle=True)]
    out += [dot(p) for p in A] + [dot(p, "accent") for p in B[1:]]
    out += [lab(0, r"$0$", "below left"), lab(1, r"$1$", "below"), lab(w, r"$w$", "right"),
            lab(z, r"$z$", "right", "accent"), lab(zw, r"$zw$", "above", "accent"),
            arc(0, 0.5, 0, cmath.phase(z), col="accent", arrow=False),
            arc(0, 0.5 + 0.08, cmath.phase(w), cmath.phase(zw), col="accent", arrow=False),
            at(polar(0.82, cmath.phase(z) / 2) , r"$\theta$", "accent"),
            at(polar(0.92, (cmath.phase(w) + cmath.phase(zw)) / 2), r"$\theta$", "accent")]
    return "\n".join(out)
