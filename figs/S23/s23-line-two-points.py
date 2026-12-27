"""S23, Chapter 4, fig:line-two-points (01-vector-equation.md, prop:line-two-points).

The line through A and B as r = a + t(b - a). Method: A = (2, 1.5), B = (5, 3.5); the script computes the
points for t = -1/2, 0, 1/2, 1, 3/2 and checks that t = 1/2 gives the midpoint and t = 1 gives B.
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

A, B = (2.0, 1.5), (5.0, 3.5)
S = 0.8


ALT = ("Axes with a rising line and five points on it: t equals minus one half, then A with t equals 0, M with t "
       "equals one half, B with t equals 1, and t equals 3 halves. The segment from A to B is thick and coloured, "
       "with M in its middle.")


@figure("s23-line-two-points", alt=ALT)
def tikz(_canvas) -> str:
    D = (B[0] - A[0], B[1] - A[1])
    P = {t: add(A, D, t) for t in (-0.5, 0, 0.5, 1, 1.5)}
    assert P[1] == B and P[0.5] == ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
    out = [STYLE] + grid(0, 7, 0, 5, S)
    out.append(rf"\draw[curve, ink] {f(add(A, D, -0.75), S)} -- {f(add(A, D, 1.75), S)};")
    out.append(rf"\draw[line width=2.6pt, accent!70] {f(A, S)} -- {f(B, S)};")
    names = {-0.5: r"t = -\tfrac{1}{2}", 0: r"A,\ t = 0", 0.5: r"M,\ t = \tfrac{1}{2}", 1: r"B,\ t = 1", 1.5: r"t = \tfrac{3}{2}"}
    for t, p in P.items():
        col = "accent" if 0 <= t <= 1 else "ink"
        out.append(rf"\fill[{col}] {f(p, S)} circle (1.9pt);")
        where = "above left=2pt" if t < 0 else "below right=2pt"
        out.append(rf"\node[{where}, font=\small, fill=white, inner sep=1pt] at {f(p, S)} {{${names[t]}$}};")
    return "\n".join(out)
