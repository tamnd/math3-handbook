"""S23, Chapter 1, fig:three-arrows (02-adding-arrows.md, thm:addition-rules (b)).

Three arrows u, v, w head to tail from P to Q, in two panels: (a) the first two grouped, (u + v) + w;
(b) the last two grouped, u + (v + w). Method: the points are running sums; the script checks that both
groupings end at Q.
"""
import math

from mhb.figlib import figure  # noqa: E402

# The look of the S23 figures until mhb.figlib lands: vectors 0.8 pt, construction 0.4 pt, curves 1.2 pt,
# one accent colour with a light tint for regions, grey (muted) for construction, ink for the rest.
STYLE = (r"\tikzset{vec/.style={-{Stealth[length=6pt,width=4.6pt]}, line width=0.8pt},"
         r" constr/.style={draw=muted, line width=0.4pt}, curve/.style={line width=1.2pt},"
         r" lbl/.style={inner sep=1.8pt}, panelcap/.style={font=\small, anchor=north}}")

U = (2.4, 0.3)
V = (0.8, 1.9)
W = (-1.6, 1.2)
SHIFT = 4.8


def add(p, q):
    return (p[0] + q[0], p[1] + q[1])


def P(p, dx):
    return f"({p[0] + dx:.3f},{p[1]:.3f})"


def side_label(p, q, text, dx, d=0.3, side=1, col="ink"):
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    ux, uy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(ux, uy)
    return rf"\node[{col}] at ({mx - side * d * uy / n + dx:.3f},{my + side * d * ux / n:.3f}) {{{text}}};"


ALT = ("The same path of three arrows u, v and w from P to Q twice, with a coloured arrow straight from P to Q. "
       "Left, (a), the bracket u plus v, plus w: a dashed arrow u plus v goes from P to the end of v. Right, (b), "
       "u plus the bracket v plus w: a dashed arrow v plus w goes from the end of u to Q.")


@figure("s23-three-arrows", alt=ALT)
def tikz(_canvas) -> str:
    P0 = (0.0, 0.0)
    P1 = add(P0, U)
    P2 = add(P1, V)
    P3 = add(P2, W)
    for q in (add(add(P0, add(U, V)), W), add(P0, add(U, add(V, W)))):
        assert math.dist(q, P3) < 1e-12
    out = [STYLE]
    groups = [(P0, P2, r"$\mathbf{u} + \mathbf{v}$", -1, 0.45), (P1, P3, r"$\mathbf{v} + \mathbf{w}$", -1, 0.5)]
    caps = [r"(a) $(\mathbf{u} + \mathbf{v}) + \mathbf{w}$", r"(b) $\mathbf{u} + (\mathbf{v} + \mathbf{w})$"]
    for k, (g0, g1, glab, gside, gd) in enumerate(groups):
        dx = k * SHIFT
        out += [
            rf"\draw[vec, muted, dashed] {P(g0, dx)} -- {P(g1, dx)};",
            rf"\draw[vec, ink] {P(P0, dx)} -- {P(P1, dx)};",
            rf"\draw[vec, ink] {P(P1, dx)} -- {P(P2, dx)};",
            rf"\draw[vec, ink] {P(P2, dx)} -- {P(P3, dx)};",
            rf"\draw[vec, accent] {P(P0, dx)} -- {P(P3, dx)};",
            side_label(P0, P1, r"$\mathbf{u}$", dx, side=-1),
            side_label(P1, P2, r"$\mathbf{v}$", dx, side=-1),
            side_label(P2, P3, r"$\mathbf{w}$", dx, side=-1),
            side_label(g0, g1, glab, dx, d=gd, side=gside, col="muted"),
            rf"\node[below left, lbl] at {P(P0, dx)} {{$P$}};",
            rf"\node[above left, lbl] at {P(P3, dx)} {{$Q$}};",
            rf"\node[panelcap] at ({dx + 1.6:.2f},-0.8) {{{caps[k]}}};",
        ]
    return "\n".join(out)
