"""S23, Chapter 4, fig:line-meet (03-intersections.md, ex:line-meet).

The lines r = (1, 1) + t(2, 1) and r = (7, 1) + s(-1, 1) meet at (5, 3), where t = 2 and s = 2. Method: the
script solves the two equations 1 + 2t = 7 - s and 1 + t = 1 + s by Cramer's rule and checks the point
on both lines.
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

A, D = (1.0, 1.0), (2.0, 1.0)
B, E = (7.0, 1.0), (-1.0, 1.0)
S = 0.72


ALT = ("Axes with two lines that cross at the marked point (5, 3). The rising line l1 has the points t equals 0 at "
       "(1, 1) and t equals 1 at (3, 2). The falling line l2 has the points s equals 0 at (7, 1) and s equals 1 at "
       "(6, 2).")


@figure("s23-line-meet", alt=ALT)
def tikz(_canvas) -> str:
    # a + t d = b + s e  <=>  t d - s e = b - a
    r = (B[0] - A[0], B[1] - A[1])
    det = D[0] * (-E[1]) - D[1] * (-E[0])
    t = (r[0] * (-E[1]) - r[1] * (-E[0])) / det
    s = (D[0] * r[1] - D[1] * r[0]) / det
    P = add(A, D, t)
    assert (t, s) == (2.0, 2.0) and P == add(B, E, s) == (5.0, 3.0)
    out = [STYLE] + grid(0, 8, 0, 5, S)
    out.append(rf"\draw[curve, ink] {f(add(A, D, -0.4), S)} -- {f(add(A, D, 3.3), S)};")
    out.append(rf"\draw[curve, ink] {f(add(B, E, -0.4), S)} -- {f(add(B, E, 3.4), S)};")
    for k in (0, 1):
        out.append(rf"\fill[ink] {f(add(A, D, k), S)} circle (1.6pt) node[below right, lbl, font=\small] {{$t = {k}$}};")
        out.append(rf"\fill[ink] {f(add(B, E, k), S)} circle (1.6pt) node[above right, lbl, font=\small] {{$s = {k}$}};")
    out.append(rf"\fill[accent] {f(P, S)} circle (2.4pt);")
    out.append(rf"\node[accent, left=6pt, yshift=2pt, font=\small] at {f(P, S)} {{$(5, 3)$}};")
    out.append(rf"\node[font=\small] at {f((7.9, 4.2), S)} {{$\ell_1$}};")
    out.append(rf"\node[font=\small] at {f((3.2, 4.6), S)} {{$\ell_2$}};")
    return "\n".join(out)
