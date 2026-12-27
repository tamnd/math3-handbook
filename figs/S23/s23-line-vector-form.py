"""S23, Chapter 4, fig:line-vector-form (01-vector-equation.md, def:line-vector-equation).

The line through A with direction d, built in three steps. Method: a = (1, 3), d = (2, 1); the points
r = a + t d for t = -1, 0, 1, 2 are computed, and the script checks that each one is a + t d and that
they lie on one line.
"""

from mhb.figlib import figure  # noqa: E402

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

A, D = (1.0, 3.0), (2.0, 1.0)
S = 0.55
SH = 5.0   # shift between panels


ALT = ("Three panels. (a), a point and a direction: the arrow a goes from O to A, and the arrow d starts at A. "
       "(b), the point a plus 2d: after a the arrow 2d goes from A to P, and the arrow a plus 2d goes from O "
       "straight to P. (c), all points a plus t d: a rising line, with O below it, has the points t equals minus "
       "1, 0, 1 and 2 at equal distances.")


@figure("s23-line-vector-form", alt=ALT)
def tikz(_canvas) -> str:
    O = (0.0, 0.0)
    ts = [-1, 0, 1, 2]
    pts = {t: add(A, D, t) for t in ts}
    for t, p in pts.items():
        assert abs(p[0] - (A[0] + t * D[0])) < 1e-12 and abs(p[1] - (A[1] + t * D[1])) < 1e-12
        assert abs((p[0] - A[0]) * D[1] - (p[1] - A[1]) * D[0]) < 1e-12
    out = [STYLE]
    for k in range(3):
        dx = k * SH
        out.append(rf"\fill[ink] {f(O, S, dx)} circle (1.5pt) node[below left, lbl] {{$O$}};")
    # (a) the position vector of A and the direction d
    out += [rf"\draw[vec, ink] {f(O, S)} -- {f(A, S)} node[midway, left, lbl] {{$\mathbf{{a}}$}};",
            rf"\draw[vec, accent] {f(A, S)} -- {f(add(A, D), S)} node[midway, above, lbl] {{$\mathbf{{d}}$}};",
            rf"\fill[ink] {f(A, S)} circle (1.5pt) node[above left, lbl] {{$A$}};"]
    # (b) the point with t = 2: first a, then 2d
    dx = SH
    P = pts[2]
    out += [rf"\draw[vec, ink] {f(O, S, dx)} -- {f(A, S, dx)} node[midway, left, lbl] {{$\mathbf{{a}}$}};",
            rf"\draw[vec, ink] {f(A, S, dx)} -- {f(P, S, dx)} node[midway, above left, lbl] {{$2\mathbf{{d}}$}};",
            rf"\draw[vec, accent] {f(O, S, dx)} -- {f(P, S, dx)} node[pos=0.55, below right, lbl] {{$\mathbf{{a}} + 2\mathbf{{d}}$}};",
            rf"\fill[ink] {f(A, S, dx)} circle (1.5pt) node[above left, lbl] {{$A$}};",
            rf"\fill[accent] {f(P, S, dx)} circle (1.8pt) node[right, lbl] {{$P$}};"]
    # (c) all the points a + t d: the line
    dx = 2 * SH
    out.append(rf"\draw[curve, accent] {f(add(A, D, -1.6), S, dx)} -- {f(add(A, D, 2.6), S, dx)};")
    for t, p in pts.items():
        out.append(rf"\fill[ink] {f(p, S, dx)} circle (1.6pt) node[below right, lbl, font=\small] {{$t = {t}$}};")
    for k, words in enumerate([r"(a) a point and a direction", r"(b) the point $\mathbf{a} + 2\mathbf{d}$", r"(c) all points $\mathbf{a} + t\mathbf{d}$"]):
        out.append(rf"\node[panelcap] at ({k * SH + 1.6:.2f},-0.75) {{{words}}};")
    return "\n".join(out)
