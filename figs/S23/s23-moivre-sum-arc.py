"""S23, Chapter 9, fig:moivre-sum-arc (03-sums.md, thm:moivre-cos-sum).

The sum 1 + z + z^2 + ... + z^5 for z = cos 30 deg + i sin 30 deg, in three panels: (a) the six unit arrows head
to tail, each turned 30 deg from the one before; (b) their ends lie on a circle with centre 1/(1 - z);
(c) the sum is the chord from 0 to the last end, of length sin(n theta/2)/sin(theta/2) = 1/sin 15 deg.
Method: partial sums s_k; the script checks |s_k - 1/(1 - z)| = 1/|1 - z| and the length of s_6.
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

S = 0.6
SHIFT = 5.6


ALT = ("Three panels. (a), head to tail: six arrows of the same length, 1, z, z squared up to z to the power 5, "
       "start at 0 and bend to the left like an arc. (b), the ends on a circle: a dashed circle with the centre 1 "
       "over the bracket 1 minus z passes through 0 and the ends of the arrows. (c), the sum: a coloured arrow "
       "goes from 0 straight to the end of the last arrow and is marked 1 plus z and so on up to z to the power 5.")


@figure("s23-moivre-sum-arc", alt=ALT)
def tikz(_canvas) -> str:
    n, t = 6, math.radians(30)
    z = polar(1, t)
    s = [sum(z ** j for j in range(k)) for k in range(n + 1)]
    c, R = 1 / (1 - z), 1 / abs(1 - z)
    for p in s:
        assert close(abs(p - c), R)
    assert close(abs(s[n]), math.sin(n * t / 2) / math.sin(t / 2)) and close(abs(s[n]), 1 / math.sin(math.radians(15)))
    out = [STYLE]
    for k in range(3):
        dx = k * SHIFT
        out += axes(-1.6, 2.6, -0.5, 4.3, dx=dx, names=(k == 0)) + [lab(0, r"$0$", "below left", dx=dx)]
        if k >= 1:
            out += [circle(c, R, dx, "constr, dashed"), dot(c, "muted", dx, 1.3)]
        for j in range(n):
            out.append(vec(s[j], s[j + 1], "ink" if k < 2 else "muted", dx))
    out += [lab((s[0] + s[1]) / 2, r"$1$", "below"), lab((s[1] + s[2]) / 2, r"$z$", "below right"),
            lab((s[2] + s[3]) / 2, r"$z^2$", "right"), lab((s[5] + s[6]) / 2, r"$z^5$", "above right")]
    out += [lab(c, r"$\tfrac{1}{1 - z}$", "right", "muted", SHIFT)]
    out += [vec(0, s[n], "accent", 2 * SHIFT), dot(s[n], "accent", 2 * SHIFT),
            lab(s[n], r"$1 + z + \dots + z^5$", "above, xshift=17pt", "accent", 2 * SHIFT)]
    out += [panelcap(0.5, -0.6, r"(a) head to tail"), panelcap(0.5 + SHIFT, -0.6, r"(b) the ends on a circle"),
            panelcap(0.5 + 2 * SHIFT, -0.6, r"(c) the sum")]
    return "\n".join(out)
