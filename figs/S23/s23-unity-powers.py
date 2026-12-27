"""S23, Chapter 10, fig:unity-powers (01-unity-equation.md, thm:uni-roots-of-unity).

The powers of w = cos(2 pi/8) + i sin(2 pi/8) on the unit circle. Each multiplication by w turns by 2 pi/8, and
w^8 = 1 closes the walk. Method: w^k computed by repeated multiplication; the script checks that w^k agrees with
cos(2 pi k/8) + i sin(2 pi k/8) and that w^8 = 1, up to 1e-12.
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

S = 1.8
N = 8


ALT = ("Eight dots at equal distances on the unit circle, joined by eight curved arrows counterclockwise: 1, "
       "omega, omega squared equals i, omega cubed, omega to the power 4 equals minus 1, omega to the power 5, "
       "omega to the power 6 equals minus i and omega to the power 7, and back to 1. The angle from 1 to omega is "
       "marked 2 pi over 8.")


@figure("s23-unity-powers", alt=ALT)
def tikz(_canvas) -> str:
    w = complex(math.cos(2 * math.pi / N), math.sin(2 * math.pi / N))
    pts = [1 + 0j]
    for _ in range(N):
        pts.append(pts[-1] * w)
    assert close(pts[N], 1)
    assert all(close(pts[k], complex(math.cos(2 * math.pi * k / N), math.sin(2 * math.pi * k / N)))
               for k in range(N))
    names = ["$1$", r"$\omega$", r"$\omega^2 = i$", r"$\omega^3$", r"$\omega^4 = -1$", r"$\omega^5$",
             r"$\omega^6 = -i$", r"$\omega^7$"]
    out = [STYLE] + axes(-1.25, 1.25, -1.2, 1.2, names=False) + [circle(0, 1)]
    # small turning arrows outside the circle, one for each multiplication by omega
    for k in range(N):
        t0 = 2 * math.pi * k / N + 0.12
        t1 = 2 * math.pi * (k + 1) / N - 0.12
        st = 1.13 * cmath.exp(1j * t0)
        out.append(rf"\draw[accent, line width=0.8pt, -{{Stealth[length=4pt]}}] {P(st)} arc "
                   rf"({math.degrees(t0):.2f}:{math.degrees(t1):.2f}:{1.13 * S:.3f});")
    out += [vec(0, pts[0]), vec(0, pts[1])]
    out.append(arc(0, 0, 2 * math.pi / N, 0.32, text=r"$\frac{2\pi}{8}$", d=0.2))
    for k in range(N):
        z = pts[k]
        out += [dot(z, "accent", r=2.0), at(1.33 * z + (0.42 if k in (2, 6) else -0.5 if k == 4 else 0.2 if k == 0 else 0), names[k])]
    out += [lab(0, "$0$", "below left")]
    return "\n".join(out)
