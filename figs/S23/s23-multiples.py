"""S23, Chapter 1, fig:multiples (03-stretching-arrows.md, def:multiple-of-vector).

Multiples t v of one vector v, one per row, each drawn from a dot on a common vertical line. A positive
multiple points the way of v, a negative one the other way, and the length is |t| times the length of v.
Method: the end of each row is the start plus t v; the script checks the length rule on each row.
"""
import math

from mhb.figlib import figure  # noqa: E402

# The look of the S23 figures until mhb.figlib lands: vectors 0.8 pt, construction 0.4 pt, curves 1.2 pt,
# one accent colour with a light tint for regions, grey (muted) for construction, ink for the rest.
STYLE = (r"\tikzset{vec/.style={-{Stealth[length=6pt,width=4.6pt]}, line width=0.8pt},"
         r" constr/.style={draw=muted, line width=0.4pt}, curve/.style={line width=1.2pt},"
         r" lbl/.style={inner sep=1.8pt}, panelcap/.style={font=\small, anchor=north}}")

V = (1.3, 0.3)
ROWS = [(1.0, r"\mathbf{v}"), (2.0, r"2\mathbf{v}"), (0.5, r"\tfrac{1}{2}\mathbf{v}"),
        (-1.0, r"-\mathbf{v}"), (-1.5, r"-1.5\,\mathbf{v}")]
GAP = 0.95


ALT = ("Five parallel arrows, one below the other, start at dots on a dotted vertical line. The arrow v points to "
       "the right, 2v is twice as long, and one half v is half as long. The arrow minus v points to the left with "
       "the length of v, and minus 1.5 v points to the left and is longer.")


@figure("s23-multiples", alt=ALT)
def tikz(_canvas) -> str:
    top, bottom = 0.5, -GAP * (len(ROWS) - 1) - 0.4
    out = [STYLE, rf"\draw[constr, dotted] (0,{top}) -- (0,{bottom:.2f});"]
    for k, (t, label) in enumerate(ROWS):
        y = -GAP * k
        x1, y1 = t * V[0], y + t * V[1]
        assert abs(math.hypot(x1, y1 - y) - abs(t) * math.hypot(*V)) < 1e-12
        col = "ink" if k == 0 else "accent"
        out.append(rf"\fill[ink] (0,{y:.2f}) circle (1.3pt);")
        out.append(rf"\draw[vec, {col}] (0,{y:.2f}) -- ({x1:.2f},{y1:.2f});")
        side = "right" if t > 0 else "left"
        out.append(rf"\node[{side}, lbl] at ({x1:.2f},{y1:.2f}) {{${label}$}};")
    return "\n".join(out)
