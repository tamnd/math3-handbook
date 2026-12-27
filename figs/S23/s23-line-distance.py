"""S23, Chapter 4, fig:line-distance (04-distance.md, thm:distance-point-line).

The distance from P = (5, 4) to the line 3x + 4y = 12 is the length of the shadow of AP on the normal
n = (3, 4), with A = (4, 0) on the line. Method: n / |n| = (0.6, 0.8); the shadow is (AP . n) / |n| = 3.8,
and the formula |3 x0 + 4 y0 - 12| / 5 gives 19 / 5 = 3.8. The script checks both, and that A F P N is a
rectangle (F the foot on the line, N the foot on the normal through A).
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

N, A, P = (3.0, 4.0), (4.0, 0.0), (5.0, 4.0)
S = 0.8


ALT = ("Axes with the falling line 3x plus 4y equals 12 through the point A at 4 on the x axis. An arrow goes from "
       "A to the point P (5, 4), and the arrow n at A has the direction at a right angle to the line. A tinted "
       "rectangle has the corners A, N, P and F, with F on the line and N in the direction of n; the equal sides "
       "FP and AN are thick.")


@figure("s23-line-distance", alt=ALT)
def tikz(_canvas) -> str:
    nn = math.hypot(*N)
    un = (N[0] / nn, N[1] / nn)
    AP = (P[0] - A[0], P[1] - A[1])
    h = dot(AP, un)
    assert abs(h - 3.8) < 1e-12 and abs(abs(dot(N, P) - 12) / nn - 3.8) < 1e-12
    Nn = add(A, un, h)
    F = add(P, un, -h)
    assert abs(dot(N, F) - 12) < 1e-12
    sides = [(F[0] - A[0], F[1] - A[1]), (Nn[0] - P[0], Nn[1] - P[1])]
    assert abs(sides[0][0] + sides[1][0]) < 1e-12 and abs(sides[0][1] + sides[1][1]) < 1e-12
    out = [STYLE] + grid(0, 7, 0, 5, S, skip=[(4, 0)])
    dline = (-4.0, 3.0)
    out += [rf"\fill[accent!10] {f(A, S)} -- {f(F, S)} -- {f(P, S)} -- {f(Nn, S)} -- cycle;",
            rf"\draw[curve, ink] {f(add(A, dline, -0.15), S)} -- {f(add(A, dline, 1.0), S)};",  # stops at (0, 3), off the tick label 3
            rf"\draw[constr, dashed] {f(A, S)} -- {f(add(A, un, 5.2), S)};",
            rf"\draw[constr] {f(P, S)} -- {f(Nn, S)};",
            rf"\draw[vec, ink] {f(A, S)} -- {f(add(A, N, 0.4), S)} node[pos=0.6, right=4pt, lbl] {{$\mathbf{{n}}$}};",
            rf"\draw[vec, ink] {f(A, S)} -- {f(P, S)} node[pos=0.62, right, lbl] {{$\overrightarrow{{AP}}$}};",
            rf"\draw[curve, accent] {f(A, S)} -- {f(Nn, S)};",
            rf"\draw[curve, accent] {f(F, S)} -- {f(P, S)};",
            rf"\fill[ink] {f(A, S)} circle (1.6pt) node[below left, lbl] {{$A$}};",
            rf"\fill[ink] {f(P, S)} circle (1.6pt) node[above left, lbl] {{$P$}};",
            rf"\fill[accent] {f(F, S)} circle (1.8pt) node[below left, lbl] {{$F$}};",
            rf"\fill[accent] {f(Nn, S)} circle (1.8pt) node[right, lbl] {{$N$}};",
            rf"\node[accent, font=\small] at {f((1.7, 3.7), S)} {{$3x + 4y = 12$}};"]
    return "\n".join(out)
