"""S23, Chapter 4, fig:line-same-line (01-vector-equation.md, pit:line-many-equations).

One line with two vector equations. Method: a = (0, 1), d = (2, 1) in (a); b = a + 2d = (4, 3) and
e = -2d in (b). The script checks that the points marked in (b) are points of the line of (a) and that
s = 1 gives A.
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

A, D = (0.0, 1.0), (2.0, 1.0)
S = 0.55
SH = 6.2


def on_line(p):
    return abs((p[0] - A[0]) * D[1] - (p[1] - A[1]) * D[0]) < 1e-12


ALT = ("The same rising line twice. Left, (a), through A, along d: the points t equals minus 1, 0, 1, 2 and 3 lie "
       "at equal distances, with t equals 0 at A, and the arrow d points up to the right. Right, (b), through B, "
       "along e equals minus 2d: the points s equals 1, one half, 0 and minus one half, with s equals 0 at B, and "
       "the arrow e is twice as long as d and points down to the left.")


@figure("s23-line-same-line", alt=ALT)
def tikz(_canvas) -> str:
    B = add(A, D, 2)
    E = (-2 * D[0], -2 * D[1])
    tpts = {t: add(A, D, t) for t in (-1, 0, 1, 2, 3)}
    spts = {s: add(B, E, s) for s in (-0.5, 0, 0.5, 1)}
    assert all(on_line(p) for p in list(tpts.values()) + list(spts.values()))
    assert spts[1] == A
    out = [STYLE]
    for k, (pts, par, base, vec, vname, pname) in enumerate([(tpts, "t", A, D, r"\mathbf{d}", "A"), (spts, "s", B, E, r"\mathbf{e}", "B")]):
        dx = k * SH
        out.append(rf"\draw[curve, accent] {f(add(A, D, -1.5), S, dx)} -- {f(add(A, D, 3.5), S, dx)};")
        for v, p in pts.items():
            lab = {-0.5: r"-\tfrac{1}{2}", 0.5: r"\tfrac{1}{2}"}.get(v, str(v))
            out.append(rf"\fill[ink] {f(p, S, dx)} circle (1.6pt) node[below right, lbl, font=\small] {{${par} = {lab}$}};")
        tip = add(base, vec, 1)
        out.append(rf"\draw[vec, ink] {f(base, S, dx - 0.25, 0.5)} -- {f(tip, S, dx - 0.25, 0.5)} node[midway, above left, lbl] {{${vname}$}};")
        out.append(rf"\node[above left, lbl] at {f(base, S, dx)} {{${pname}$}};")
    out.append(rf"\node[panelcap] at ({1.4:.2f},-0.85) {{(a) through $A$, along $\mathbf{{d}}$}};")
    out.append(rf"\node[panelcap] at ({SH + 1.4:.2f},-0.85) {{(b) through $B$, along $\mathbf{{e}} = -2\mathbf{{d}}$}};")
    return "\n".join(out)
