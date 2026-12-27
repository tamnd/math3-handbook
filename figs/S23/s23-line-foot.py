"""S23, Chapter 4, fig:line-foot (04-distance.md, prop:line-foot).

The foot F of the perpendicular from P to the line a + t d. Method: a = (1, 1), d = (3, 1), p = (3, 4);
t0 = d . (p - a) / (d . d) = 9/10 gives F = (3.7, 1.9). The script checks that PF is perpendicular to d and
that |PF| = 7 / sqrt(10), the value of the distance formula for x - 3y = -2.
"""

# The look of the S23 figures until mhb.figlib lands: vectors 0.8 pt, construction 0.4 pt, curves 1.2 pt,
# one accent colour with a light tint for regions, grey (muted) for construction, ink for the rest.
STYLE = (r"\tikzset{vec/.style={-{Stealth[length=6pt,width=4.6pt]}, line width=0.8pt},"
         r" constr/.style={draw=muted, line width=0.4pt}, curve/.style={line width=1.2pt},"
         r" lbl/.style={inner sep=1.8pt}, panelcap/.style={font=\small, anchor=north}}")


def f(q, s=1.0, dx=0.0, dy=0.0):
    """TikZ coordinate of the point q, scaled by s and shifted by (dx, dy)."""
    return f"({q[0] * s + dx:.3f},{q[1] * s + dy:.3f})"


def grid(x0, x1, y0, y1, s=1.0, dx=0.0, dy=0.0, ticks=True, skip=()):
    """A light square grid with the two axes and small numbers on them."""
    out = [rf"\draw[constr, muted!45] {f((x0, y0), s, dx, dy)} grid[step={s}] {f((x1, y1), s, dx, dy)};",
           rf"\draw[-{{Stealth[length=4pt]}}, ink, line width=0.5pt] {f((x0, 0), s, dx, dy)} -- {f((x1 + 0.5, 0), s, dx, dy)} node[right, lbl] {{$x$}};",
           rf"\draw[-{{Stealth[length=4pt]}}, ink, line width=0.5pt] {f((0, y0), s, dx, dy)} -- {f((0, y1 + 0.5), s, dx, dy)} node[above, lbl] {{$y$}};"]
    if ticks:
        for k in range(x0, x1 + 1):
            if k and (k, 0) not in skip:
                out.append(rf"\node[below, font=\scriptsize, muted, inner sep=1.5pt] at {f((k, 0), s, dx, dy)} {{${k}$}};")
        for k in range(y0, y1 + 1):
            if k and (0, k) not in skip:
                out.append(rf"\node[left, font=\scriptsize, muted, inner sep=1.5pt] at {f((0, k), s, dx, dy)} {{${k}$}};")
    return out


def add(p, q, t=1.0):
    return (p[0] + t * q[0], p[1] + t * q[1])


def dot(p, q):
    return p[0] * q[0] + p[1] * q[1]

import math

from mhb.figlib import figure  # noqa: E402

A, D, P = (1.0, 1.0), (3.0, 1.0), (3.0, 4.0)
S = 0.9


ALT = ("Axes with a rising line through the point A (1, 1) in the direction of the arrow d. An arrow goes from A "
       "to the point P (3, 4). A coloured segment goes from P to the point F on the line and meets the line at a "
       "right angle.")


@figure("s23-line-foot", alt=ALT)
def tikz(_canvas) -> str:
    t0 = dot(D, (P[0] - A[0], P[1] - A[1])) / dot(D, D)
    F = add(A, D, t0)
    PF = (F[0] - P[0], F[1] - P[1])
    assert abs(t0 - 0.9) < 1e-12 and abs(dot(PF, D)) < 1e-12
    assert abs(math.hypot(*PF) - abs(P[0] - 3 * P[1] + 2) / math.sqrt(10)) < 1e-12
    u = (D[0] / math.sqrt(10) * 0.2, D[1] / math.sqrt(10) * 0.2)
    v = (-PF[0] / math.hypot(*PF) * 0.2, -PF[1] / math.hypot(*PF) * 0.2)
    out = [STYLE] + grid(0, 6, 0, 5, S)
    out += [rf"\draw[curve, ink] {f(add(A, D, -0.3), S)} -- {f(add(A, D, 1.6), S)};",
            rf"\draw[constr] {f(add(F, u, -1), S)} -- {f(add(add(F, u, -1), v), S)} -- {f(add(F, v), S)};",
            rf"\draw[vec, ink] {f(A, S)} -- {f(add(A, D), S)} node[pos=0.5, below right, lbl] {{$\mathbf{{d}}$}};",
            rf"\draw[vec, ink] {f(A, S)} -- {f(P, S)} node[midway, above left, lbl] {{$\overrightarrow{{AP}}$}};",
            rf"\draw[curve, accent] {f(P, S)} -- {f(F, S)};",
            rf"\fill[ink] {f(A, S)} circle (1.6pt) node[below, lbl] {{$A$}};",
            rf"\fill[ink] {f(P, S)} circle (1.6pt) node[above=2pt, lbl] {{$P$}};",
            rf"\fill[accent] {f(F, S)} circle (2pt) node[below=4pt, lbl] {{$F$}};"]
    return "\n".join(out)
