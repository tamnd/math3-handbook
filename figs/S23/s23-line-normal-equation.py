"""S23, Chapter 4, fig:line-normal-equation (02-normal-vector.md, ex:line-normal-equation).

The line 3x + 4y = 12 with its normal vector n = (3, 4) and a direction vector d = (-4, 3), both drawn at
the point (2, 1.5) of the line at a third of their length. Method: the intercepts (4, 0) and (0, 3) solve the
equation, and the script checks n . d = 0 and that (2, 1.5) is on the line.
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

N, D, M = (3.0, 4.0), (-4.0, 3.0), (2.0, 1.5)
S = 0.9


ALT = ("Axes with the line 3x plus 4y equals 12 from (0, 3) down to (4, 0). At the point (2, 1.5) of the line two "
       "arrows start: d along the line, up to the left, and the coloured arrow n at a right angle to the line, up "
       "to the right.")


@figure("s23-line-normal-equation", alt=ALT)
def tikz(_canvas) -> str:
    X, Y = (4.0, 0.0), (0.0, 3.0)
    for p in (X, Y, M):
        assert dot(N, p) == 12
    assert dot(N, D) == 0
    k = 1 / 3
    out = [STYLE] + grid(0, 5, 0, 4, S)
    # the line from axis to axis: past the axes it would cross the tick labels 3 and 4
    out.append(rf"\draw[curve, ink] {f(Y, S)} -- {f(X, S)};")
    out.append(rf"\draw[vec, accent] {f(M, S)} -- {f(add(M, N, k), S)} node[above right, lbl] {{$\mathbf{{n}}$}};")
    out.append(rf"\draw[vec, ink] {f(M, S)} -- {f(add(M, D, 0.25), S)} node[below left, lbl] {{$\mathbf{{d}}$}};")
    for p in (X, Y):
        out.append(rf"\fill[ink] {f(p, S)} circle (1.6pt);")
    out.append(rf"\node[above right, lbl] at {f(X, S)} {{$(4, 0)$}};")
    out.append(rf"\node[above right, lbl] at {f(Y, S)} {{$(0, 3)$}};")
    out.append(rf"\fill[ink] {f(M, S)} circle (1.6pt);")
    out.append(rf"\node[below left, lbl] at {f(M, S)} {{$(2, 1.5)$}};")
    out.append(rf"\node[accent, font=\small] at {f((4.4, 3.7), S)} {{$3x + 4y = 12$}};")
    return "\n".join(out)
