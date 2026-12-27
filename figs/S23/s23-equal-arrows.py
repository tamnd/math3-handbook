"""S23, Chapter 1, fig:equal-arrows (01-moves-and-arrows.md, prop:equal-arrows-midpoint).

The test for equal arrows in two panels: (a) four points not on one line, where AB = CD makes ABDC a
parallelogram and its diagonals AD and BC share the midpoint M; (b) four points on one line, with numbers
a, b, c, d and a + d = b + c. Method: D = C + (B - A) in both panels; the script checks that the midpoints of
AD and BC agree.
"""
import math

from mhb.figlib import figure  # noqa: E402

# The look of the S23 figures until mhb.figlib lands: vectors 0.8 pt, construction 0.4 pt, curves 1.2 pt,
# one accent colour with a light tint for regions, grey (muted) for construction, ink for the rest.
STYLE = (r"\tikzset{vec/.style={-{Stealth[length=6pt,width=4.6pt]}, line width=0.8pt},"
         r" constr/.style={draw=muted, line width=0.4pt}, curve/.style={line width=1.2pt},"
         r" lbl/.style={inner sep=1.8pt}, panelcap/.style={font=\small, anchor=north}}")

A, B, C = (0.0, 0.0), (2.6, 0.6), (0.9, 1.9)
LINE = {"A": 0.0, "B": 2.0, "C": 1.0}     # numbers on the line in panel (b), in cm
SHIFT = 5.2


def P(p, dx=0.0, dy=0.0):
    return f"({p[0] + dx:.3f},{p[1] + dy:.3f})"


ALT = ("Left, (a), not on one line: parallel arrows of the same length go from A to B and from C to D. The tinted "
       "parallelogram with the corners A, B, D and C has the diagonals AD and BC, which cross at M. Right, (b), on "
       "one line: the points A, C, B and D stand at equal distances on a line, with a mark M in the middle; one "
       "arrow goes from A to B, another from C to D.")


@figure("s23-equal-arrows", alt=ALT)
def tikz(_canvas) -> str:
    D = (C[0] + B[0] - A[0], C[1] + B[1] - A[1])
    M = ((A[0] + D[0]) / 2, (A[1] + D[1]) / 2)
    assert math.dist(M, ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2)) < 1e-12
    out = [STYLE,
           rf"\fill[accent!10] {P(A)} -- {P(B)} -- {P(D)} -- {P(C)} -- cycle;",
           rf"\draw[constr] {P(A)} -- {P(D)};", rf"\draw[constr] {P(B)} -- {P(C)};",
           rf"\draw[vec, accent] {P(A)} -- {P(B)};", rf"\draw[vec, accent] {P(C)} -- {P(D)};",
           rf"\fill[ink] {P(M)} circle (1.5pt) node[below=2pt, lbl] {{$M$}};"]
    for name, p, pos in [("A", A, "below left"), ("B", B, "below right"), ("C", C, "above left"), ("D", D, "above right")]:
        out.append(rf"\node[{pos}, lbl] at {P(p)} {{${name}$}};")
    # (b): numbers on a line
    a, b, c = LINE["A"], LINE["B"], LINE["C"]
    d = c + b - a
    assert abs((a + d) / 2 - (b + c) / 2) < 1e-12
    y = 0.9
    x0 = SHIFT - 0.3
    out.append(rf"\draw[constr] ({x0:.2f},{y}) -- ({SHIFT + d + 0.5:.2f},{y});")
    out.append(rf"\draw[vec, accent] ({SHIFT + a:.2f},{y + 0.35:.2f}) -- ({SHIFT + b:.2f},{y + 0.35:.2f});")
    out.append(rf"\draw[vec, accent] ({SHIFT + c:.2f},{y - 0.65:.2f}) -- ({SHIFT + d:.2f},{y - 0.65:.2f});")
    for name, x in [("A", a), ("B", b), ("C", c), ("D", d)]:
        out.append(rf"\fill[ink] ({SHIFT + x:.2f},{y}) circle (1.5pt);")
        out.append(rf"\node[above, lbl] at ({SHIFT + x:.2f},{y + 0.5:.2f}) {{${name}$}};")
    m = (a + d) / 2
    out.append(rf"\draw[ink, line width=0.8pt] ({SHIFT + m:.2f},{y - 0.12:.2f}) -- ({SHIFT + m:.2f},{y + 0.12:.2f});")
    out.append(rf"\node[below, lbl] at ({SHIFT + m:.2f},{y - 0.08:.2f}) {{$M$}};")
    out.append(rf"\node[panelcap] at (1.7,-0.9) {{(a) not on one line}};")
    out.append(rf"\node[panelcap] at ({SHIFT + 1.5:.2f},-0.9) {{(b) on one line}};")
    return "\n".join(out)
