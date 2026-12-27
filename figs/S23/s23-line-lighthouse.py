"""S23, Chapter 4, fig:line-lighthouse (04-distance.md, ex:line-lighthouse).

The ship of the opening passes closest to the lighthouse L = (6, 6) at t = 3 (12:30), at the point (7, 4),
at the distance sqrt(5), about 2.24 km. Method: t0 = d . (l - a) / (d . d) = 15 / 5 = 3; the script checks
that the closest point is the foot of the perpendicular and agrees with |x - 2y + 1| / sqrt(5).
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

A, D, L = (1.0, 1.0), (2.0, 1.0), (6.0, 6.0)
S = 0.62


ALT = ("Axes with a dashed rising line and five dots on it at (1, 1), (3, 2), (5, 3), (7, 4) and (9, 5). A "
       "lighthouse L stands at (6, 6) above the line. A segment of length square root of 5 goes from L to the dot "
       "(7, 4), marked C, 12:30, and meets the line at a right angle.")


@figure("s23-line-lighthouse", alt=ALT)
def tikz(_canvas) -> str:
    t0 = dot(D, (L[0] - A[0], L[1] - A[1])) / dot(D, D)
    C = add(A, D, t0)
    assert t0 == 3 and C == (7.0, 4.0)
    dist = math.hypot(L[0] - C[0], L[1] - C[1])
    assert abs(dist - abs(L[0] - 2 * L[1] + 1) / math.sqrt(5)) < 1e-12
    # the distance from L to the ship at step t is least at t0
    assert all(math.hypot(*(lambda p: (p[0] - L[0], p[1] - L[1]))(add(A, D, t0 + h))) > dist for h in (-0.1, 0.1))
    out = [STYLE] + grid(0, 10, 0, 7, S)
    out.append(rf"\draw[curve, ink, dashed] {f(add(A, D, -0.4), S)} -- {f(add(A, D, 4.6), S)};")
    for t in range(5):
        col = "accent" if t == 3 else "ink"
        out.append(rf"\fill[{col}] {f(add(A, D, t), S)} circle (1.8pt);")
    u = (D[0] / math.sqrt(5) * 0.3, D[1] / math.sqrt(5) * 0.3)
    v = ((L[0] - C[0]) / dist * 0.3, (L[1] - C[1]) / dist * 0.3)
    out.append(rf"\draw[constr] {f(add(C, u, -1), S)} -- {f(add(add(C, u, -1), v), S)} -- {f(add(C, v), S)};")
    out.append(rf"\draw[curve, accent] {f(C, S)} -- {f(L, S)} node[midway, right, lbl] {{$\sqrt{{5}}$}};")
    lx, ly = L
    out.append(rf"\draw[ink, line width=0.6pt] ({lx * S - 0.14:.3f},{ly * S - 0.16:.3f}) -- ({lx * S:.3f},{ly * S + 0.26:.3f}) -- ({lx * S + 0.14:.3f},{ly * S - 0.16:.3f}) -- cycle;")
    out.append(rf"\node[above left, lbl] at {f(L, S, 0, 0.15)} {{$L$}};")
    out.append(rf"\node[below right=1pt, accent, font=\small] at {f(C, S)} {{$C$, 12:30}};")
    return "\n".join(out)
