"""S23, Chapter 1, fig:head-to-tail (02-adding-arrows.md, thm:triangle-rule).

The triangle rule in three panels: (a) two vectors u and v drawn anywhere, (b) v drawn from the end of u,
(c) the sum u + v from the start of u to the end of v. Method: B = A + v with A = O + u; the script checks
that the arrow of v in panel (a) has the same steps as the arrow from A to B.
"""
import math

from mhb.figlib import figure  # noqa: E402

# The look of the S23 figures until mhb.figlib lands: vectors 0.8 pt, construction 0.4 pt, curves 1.2 pt,
# one accent colour with a light tint for regions, grey (muted) for construction, ink for the rest.
STYLE = (r"\tikzset{vec/.style={-{Stealth[length=6pt,width=4.6pt]}, line width=0.8pt},"
         r" constr/.style={draw=muted, line width=0.4pt}, curve/.style={line width=1.2pt},"
         r" lbl/.style={inner sep=1.8pt}, panelcap/.style={font=\small, anchor=north}}")

U = (2.5, 0.7)
V = (0.8, 1.8)
SHIFT = 4.6          # cm between the panels
V_START = (2.9, -0.4)  # where v is drawn in panel (a)


def add(p, q):
    return (p[0] + q[0], p[1] + q[1])


def P(p, dx=0.0):
    return f"({p[0] + dx:.3f},{p[1]:.3f})"


def side_label(p, q, text, dx, d=0.3, side=1, col="ink"):
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    ux, uy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(ux, uy)
    return rf"\node[{col}] at ({mx - side * d * uy / n + dx:.3f},{my + side * d * ux / n:.3f}) {{{text}}};"


ALT = ("Three panels. (a), two vectors: the arrows u and v stand apart from each other. (b), v from the end of u: "
       "u goes from O to A, and v goes on from A to B. (c), the sum: the same path, and a coloured arrow u plus v "
       "goes straight from O to B.")


@figure("s23-head-to-tail", alt=ALT)
def tikz(_canvas) -> str:
    O = (0.0, 0.0)
    A = add(O, U)
    B = add(A, V)
    va = (V_START, add(V_START, V))
    assert abs((va[1][0] - va[0][0]) - (B[0] - A[0])) < 1e-12 and abs((va[1][1] - va[0][1]) - (B[1] - A[1])) < 1e-12
    out = [STYLE]
    # (a)
    dx = 0.0
    out += [rf"\draw[vec, ink] {P(O, dx)} -- {P(A, dx)};", rf"\draw[vec, ink] {P(va[0], dx)} -- {P(va[1], dx)};",
            side_label(O, A, r"$\mathbf{u}$", dx, side=-1), side_label(va[0], va[1], r"$\mathbf{v}$", dx, side=-1)]
    # (b) and (c)
    for k in (1, 2):
        dx = k * SHIFT
        out += [rf"\draw[vec, ink] {P(O, dx)} -- {P(A, dx)};", rf"\draw[vec, ink] {P(A, dx)} -- {P(B, dx)};",
                side_label(O, A, r"$\mathbf{u}$", dx, side=-1), side_label(A, B, r"$\mathbf{v}$", dx, side=-1),
                rf"\node[below left, lbl] at {P(O, dx)} {{$O$}};", rf"\node[below right, lbl] at {P(A, dx)} {{$A$}};",
                rf"\node[above right, lbl] at {P(B, dx)} {{$B$}};"]
    dx = 2 * SHIFT
    out += [rf"\draw[vec, accent] {P(O, dx)} -- {P(B, dx)};",
            side_label(O, B, r"$\mathbf{u} + \mathbf{v}$", dx, d=0.55, col="accent")]
    y = -0.9
    caps = [r"(a) two vectors", r"(b) $\mathbf{v}$ from the end of $\mathbf{u}$", r"(c) the sum"]
    for k, c in enumerate(caps):
        out.append(rf"\node[panelcap] at ({k * SHIFT + 1.7:.2f},{y}) {{{c}}};")
    return "\n".join(out)
