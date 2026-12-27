"""S23, Chapter 4, fig:line-opening (index.md).

A ship on a radar grid, seen every 10 minutes, and a lighthouse L. Method: the position at step t is
a + t d with a = (1, 1) and d = (2, 1) (km per 10 minutes); the script checks that the five dots lie on
one line and that the step between neighbours is d.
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

A, D, L = (1, 1), (2, 1), (6, 6)
S = 0.62


ALT = ("Axes with a dashed rising line and five dots marked 12:00 at (1, 1), 12:10 at (3, 2), 12:20 at (5, 3), "
       "12:30 at (7, 4) and 12:40 at (9, 5). The arrow d goes from the first dot to the second. A lighthouse L "
       "stands at (6, 6), above the line.")


@figure("s23-line-opening", alt=ALT)
def tikz(_canvas) -> str:
    pts = [add(A, D, t) for t in range(5)]
    for p, q in zip(pts, pts[1:]):
        assert (q[0] - p[0], q[1] - p[1]) == D
    for p in pts:
        assert (p[0] - A[0]) * D[1] - (p[1] - A[1]) * D[0] == 0
    out = [STYLE] + grid(0, 10, 0, 7, S)
    out.append(rf"\draw[curve, ink, dashed] {f(add(A, D, -0.4), S)} -- {f(add(A, D, 4.6), S)};")
    times = ["12:00", "12:10", "12:20", "12:30", "12:40"]
    for p, tm in zip(pts, times):
        out.append(rf"\fill[accent] {f(p, S)} circle (2.2pt);")
        out.append(rf"\node[below right=1pt, font=\small] at {f(p, S)} {{{tm}}};")
    out.append(rf"\draw[vec, accent] {f(pts[0], S)} -- {f(pts[1], S)} node[midway, above left, lbl] {{$\mathbf{{d}}$}};")
    lx, ly = L
    out.append(rf"\draw[ink, line width=0.6pt] ({lx * S - 0.14:.3f},{ly * S - 0.16:.3f}) -- ({lx * S:.3f},{ly * S + 0.26:.3f}) -- ({lx * S + 0.14:.3f},{ly * S - 0.16:.3f}) -- cycle;")
    out.append(rf"\node[above left, lbl] at {f(L, S, 0, 0.15)} {{$L$}};")
    return "\n".join(out)
