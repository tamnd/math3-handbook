"""S23, Chapter 4, fig:line-three-cases (03-intersections.md, thm:lines-meet-plane).

Two lines in a plane meet in one point, in no point or in every point. Method: (a) directions (2, 1) and
(-1, 2), which are not parallel, meeting at (2, 1.5); (b) the same direction (2, 1) through two points with
different values of x - 2y; (c) one line given twice. The script checks each case by the cross term
d1 e2 - d2 e1 and by the value of x - 2y.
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

S = 0.7
SH = 4.4


ALT = ("Three panels with two lines each. (a), one point: the lines cross at a marked point. (b), no point: the "
       "lines are parallel and apart. (c), every point: the two lines lie on each other.")


@figure("s23-line-three-cases", alt=ALT)
def tikz(_canvas) -> str:
    d, e = (2.0, 1.0), (-1.0, 2.0)
    cross = lambda u, v: u[0] * v[1] - u[1] * v[0]
    assert cross(d, e) != 0
    P = (2.0, 1.5)
    a1, a2 = (0.0, 1.2), (0.0, 2.4)
    assert cross(d, d) == 0 and (a1[0] - 2 * a1[1]) != (a2[0] - 2 * a2[1])
    out = [STYLE]
    # (a) one point
    out.append(rf"\draw[curve, ink] {f(add(P, d, -1.0), S)} -- {f(add(P, d, 1.0), S)};")
    out.append(rf"\draw[curve, ink] {f(add(P, e, -0.75), S)} -- {f(add(P, e, 0.75), S)};")
    out.append(rf"\fill[accent] {f(P, S)} circle (2.4pt);")
    # (b) no point
    dx = SH
    for a in (a1, a2):
        out.append(rf"\draw[curve, ink] {f(a, S, dx)} -- {f(add(a, d, 2.0), S, dx)};")
    # (c) every point
    dx = 2 * SH
    out.append(rf"\draw[line width=3.2pt, accent!45] {f(a1, S, dx)} -- {f(add(a1, d, 2.0), S, dx)};")
    out.append(rf"\draw[curve, ink] {f(a1, S, dx)} -- {f(add(a1, d, 2.0), S, dx)};")
    for k, words in enumerate(["(a) one point", "(b) no point", "(c) every point"]):
        out.append(rf"\node[panelcap] at ({k * SH + 1.4:.2f},-0.35) {{{words}}};")
    return "\n".join(out)
