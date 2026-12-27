"""S23, Chapter 4, fig:line-normal (02-normal-vector.md, prop:line-normal-equation).

A line through A with a normal vector n: a point P is on the line exactly when AP is perpendicular to n.
Method: a = (2, 1.5), n = (1, 2), direction d = (-2, 1); P = a + 1.1 d and a point Q off the line. The script
checks n . d = 0, n . (p - a) = 0 and n . (q - a) != 0.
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

A, N, D = (2.0, 1.5), (1.0, 2.0), (-2.0, 1.0)
S = 1.0


ALT = ("A falling line through the points P and A. At A a coloured arrow n stands at a right angle to the line. "
       "The arrow from A to P lies along the line. A dashed arrow goes from A to a point Q off the line and is not "
       "at a right angle to n.")


@figure("s23-line-normal", alt=ALT)
def tikz(_canvas) -> str:
    assert dot(N, D) == 0
    P = add(A, D, 1.1)
    Q = (3.6, 3.4)
    assert abs(dot(N, (P[0] - A[0], P[1] - A[1]))) < 1e-12
    assert abs(dot(N, (Q[0] - A[0], Q[1] - A[1]))) > 1
    k = 0.55
    tipN = add(A, N, k)
    u = (N[0] / 5 ** 0.5 * 0.22, N[1] / 5 ** 0.5 * 0.22)
    w = (D[0] / 5 ** 0.5 * 0.22, D[1] / 5 ** 0.5 * 0.22)
    out = [STYLE,
           rf"\draw[curve, ink] {f(add(A, D, -0.9), S)} -- {f(add(A, D, 1.5), S)};",
           rf"\draw[constr] {f(add(A, w), S)} -- {f(add(add(A, w), u), S)} -- {f(add(A, u), S)};",
           rf"\draw[vec, accent] {f(A, S)} -- {f(tipN, S)} node[above right, lbl] {{$\mathbf{{n}}$}};",
           rf"\draw[vec, ink] {f(A, S)} -- {f(P, S)} node[pos=0.55, below left, lbl] {{$\overrightarrow{{AP}}$}};",
           rf"\draw[vec, ink, dashed] {f(A, S)} -- {f(Q, S)} node[pos=0.6, below right, lbl] {{$\overrightarrow{{AQ}}$}};",
           rf"\fill[ink] {f(A, S)} circle (1.6pt) node[below left, lbl] {{$A$}};",
           rf"\fill[ink] {f(P, S)} circle (1.6pt) node[above right, lbl] {{$P$}};",
           rf"\fill[ink] {f(Q, S)} circle (1.6pt) node[above=2.5pt, lbl] {{$Q$}};"]
    return "\n".join(out)
