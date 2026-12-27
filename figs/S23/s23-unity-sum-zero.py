"""S23, Chapter 10, fig:unity-sum-zero (03-sums-and-products.md, thm:uni-sum-zero).

The five fifth roots of unity as arrows. (a) The arrows from 0. (b) The same arrows head to tail: the walk ends
where it starts, so the sum is 0, and the path is a regular pentagon. Method: the partial sums 1 + w + ... + w^k;
the script checks that the last partial sum is 0 up to 1e-12 and that each step turns by 2 pi/5.
"""

import cmath
import math

from mhb.figlib import figure  # noqa: E402

# The look of the S23 figures until mhb.figlib lands: vectors 0.8 pt, construction 0.4 pt, curves 1.2 pt,
# one accent colour with a light tint for regions, grey (muted) for construction, ink for the rest.
STYLE = (r"\tikzset{vec/.style={-{Stealth[length=6pt,width=4.6pt]}, line width=0.8pt},"
         r" constr/.style={draw=muted, line width=0.4pt}, curve/.style={line width=1.2pt},"
         r" lbl/.style={inner sep=1.8pt}, panelcap/.style={font=\small, anchor=north}}")

S = 1.0  # cm for one unit


def P(z, dx=0.0):
    """TikZ point for the complex number z, moved dx units to the right (for panels)."""
    return f"({(z.real + dx) * S:.3f},{z.imag * S:.3f})"


def axes(x0, x1, y0, y1, dx=0.0, names=True):
    out = [rf"\draw[constr, -{{Stealth[length=4pt]}}] {P(complex(x0, 0), dx)} -- {P(complex(x1, 0), dx)};",
           rf"\draw[constr, -{{Stealth[length=4pt]}}] {P(complex(0, y0), dx)} -- {P(complex(0, y1), dx)};"]
    if names:
        out += [rf"\node[below, lbl, muted, font=\small] at {P(complex(x1, 0), dx)} {{$\operatorname{{Re}}$}};",
                rf"\node[left, lbl, muted, font=\small] at {P(complex(0, y1), dx)} {{$\operatorname{{Im}}$}};"]
    return out


def circle(c, r, opt="constr", dx=0.0):
    return rf"\draw[{opt}] {P(c, dx)} circle ({r * S:.3f});"


def vec(p, q, col="ink", dx=0.0, opt=""):
    return rf"\draw[vec, {col}{', ' + opt if opt else ''}] {P(p, dx)} -- {P(q, dx)};"


def seg(p, q, opt="constr", dx=0.0):
    return rf"\draw[{opt}] {P(p, dx)} -- {P(q, dx)};"


def poly(pts, opt, dx=0.0, closed=True):
    return rf"\draw[{opt}] " + " -- ".join(P(z, dx) for z in pts) + (" -- cycle;" if closed else ";")


def fillpoly(pts, col="accent!12", dx=0.0):
    return rf"\fill[{col}] " + " -- ".join(P(z, dx) for z in pts) + " -- cycle;"


def lab(p, text, pos, col="ink", dx=0.0):
    return rf"\node[{pos}, lbl, {col}] at {P(p, dx)} {{{text}}};"


def at(p, text, col="ink", dx=0.0):
    return rf"\node[{col}] at {P(p, dx)} {{{text}}};"


def dot(p, col="ink", dx=0.0, r=1.6):
    return rf"\fill[{col}] {P(p, dx)} circle ({r}pt);"


def odot(p, col="ink", dx=0.0, r=1.8):
    return rf"\draw[{col}, line width=0.6pt, fill=white] {P(p, dx)} circle ({r}pt);"


def panelcap(x, y, text):
    return rf"\node[panelcap] at {P(complex(x, y))} {{{text}}};"


def close(z, w, eps=1e-12):
    return abs(z - w) < eps


def arc(c, t0, t1, r, dx=0.0, col="ink!70", text=None, d=0.3, opt="constr"):
    """Arc about c from the angle t0 to t1 (radians, counterclockwise), with an optional label."""
    st = c + r * cmath.exp(1j * t0)
    out = rf"\draw[{opt}, draw={col}] {P(st, dx)} arc ({math.degrees(t0):.2f}:{math.degrees(t1):.2f}:{r * S:.3f});"
    if text:
        out += "\n" + at(c + (r + d) * cmath.exp(1j * (t0 + t1) / 2), text, col.split("!")[0], dx)
    return out

S = 1.25
SHIFT = 3.6
N = 5


ALT = ("Left, (a), from 0: five arrows 1, omega and its powers 2, 3 and 4 go from 0 to points at equal distances "
       "on the unit circle. Right, (b), head to tail: the same five arrows, each drawn from the end of the one "
       "before, form a regular pentagon that starts and ends at 0.")


@figure("s23-unity-sum-zero", alt=ALT)
def tikz(_canvas) -> str:
    w = cmath.exp(2j * math.pi / N)
    steps = [w ** k for k in range(N)]
    part = [0j]
    for s in steps:
        part.append(part[-1] + s)
    assert abs(part[-1]) < 1e-12
    assert all(close(steps[k + 1] / steps[k], w) for k in range(N - 1))
    names = ["$1$", r"$\omega$", r"$\omega^2$", r"$\omega^3$", r"$\omega^4$"]
    pos = ["right", "above right", "left", "left", "below right"]
    out = [STYLE]
    out += axes(-1.3, 1.45, -1.25, 1.3, names=False) + [circle(0, 1)]
    for k, z in enumerate(steps):
        out += [vec(0, z, "accent"), lab(z, names[k], pos[k])]
    # (b): the base of the pentagon is the first step, so centre the picture on it
    c = sum(part[:N]) / N
    dx = SHIFT - c.real
    out += [fillpoly(part[:N], dx=dx)]
    for k in range(N):
        out += [vec(part[k], part[k + 1], "accent", dx)]
        mid = (part[k] + part[k + 1]) / 2
        out.append(at(mid + 0.24 * (mid - c) / abs(mid - c), names[k], dx=dx))
    out += [dot(0, "ink", dx, r=2.0), lab(0, "$0$", "below left", dx=dx)]
    out += [panelcap(0, -1.4, "(a) from $0$"), panelcap(SHIFT, -1.4, "(b) head to tail")]
    return "\n".join(out)
