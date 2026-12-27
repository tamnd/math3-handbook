"""S23, Chapter 4, fig:line-angle (02-normal-vector.md, prop:line-angle).

The angle between two lines. Method: direction vectors d = (3, 1) and e = (-2, 3); the angle between d and
e is arccos(-3 / sqrt(130)), about 105.3 degrees, and between d and -e it is about 74.7 degrees. The script
computes both from the dot product and checks that they add up to 180 degrees.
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

D, E = (3.0, 1.0), (-2.0, 3.0)
S = 0.62
SH = 5.4


def ang(u, v):
    return math.degrees(math.acos(dot(u, v) / math.hypot(*u) / math.hypot(*v)))


ALT = ("The same two crossing lines twice. Left, (a), d and e: the arrow d points to the right, the arrow e up to "
       "the left, and the angle between them is 105.3 degrees. Right, (b), d and minus e: the arrow minus e points "
       "down to the right along the same line, and the angle between it and d is 74.7 degrees.")


@figure("s23-line-angle", alt=ALT)
def tikz(_canvas) -> str:
    th, ph = ang(D, E), ang(D, (-E[0], -E[1]))
    assert abs(th + ph - 180) < 1e-9 and th > 90 > ph
    C = (2.6, 2.2)
    out = [STYLE]
    a_d = math.degrees(math.atan2(D[1], D[0]))
    a_e = math.degrees(math.atan2(E[1], E[0]))
    for k, (e, a2, val) in enumerate([(E, a_e, th), ((-E[0], -E[1]), a_e - 180, ph)]):
        dx = k * SH
        out.append(rf"\draw[curve, muted!80] {f(add(C, D, -0.9), S, dx)} -- {f(add(C, D, 0.9), S, dx)};")
        out.append(rf"\draw[curve, muted!80] {f(add(C, E, -0.75), S, dx)} -- {f(add(C, E, 0.75), S, dx)};")
        lo, hi = (a_d, a2) if a2 > a_d else (a2, a_d)
        r = 0.55
        out.append(rf"\fill[accent!15] {f(C, S, dx)} -- ++({lo:.2f}:{r:.2f}) arc[start angle={lo:.2f}, end angle={hi:.2f}, radius={r:.2f}] -- cycle;")
        out.append(rf"\draw[accent, line width=0.6pt] {f(C, S, dx)} ++({lo:.2f}:{r:.2f}) arc[start angle={lo:.2f}, end angle={hi:.2f}, radius={r:.2f}];")
        mid = math.radians((lo + hi) / 2)
        out.append(rf"\node[accent, font=\small] at ({C[0] * S + dx + 0.95 * math.cos(mid):.3f},{C[1] * S + 0.95 * math.sin(mid):.3f}) {{${val:.1f}^\circ$}};")
        out.append(rf"\draw[vec, ink] {f(C, S, dx)} -- {f(add(C, D, 0.7), S, dx)} node[below right, lbl] {{$\mathbf{{d}}$}};")
        name = r"\mathbf{e}" if k == 0 else r"-\mathbf{e}"
        out.append(rf"\draw[vec, ink] {f(C, S, dx)} -- {f(add(C, e, 0.55), S, dx)} node[left, lbl] {{${name}$}};")
        out.append(rf"\fill[ink] {f(C, S, dx)} circle (1.5pt);")
    out.append(rf"\node[panelcap] at ({C[0] * S:.2f},-0.2) {{(a) $\mathbf{{d}}$ and $\mathbf{{e}}$}};")
    out.append(rf"\node[panelcap] at ({C[0] * S + SH:.2f},-0.2) {{(b) $\mathbf{{d}}$ and $-\mathbf{{e}}$}};")
    return "\n".join(out)
