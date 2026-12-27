"""S23, Chapter 1, fig:same-move (01-moves-and-arrows.md).

A translation moves every point of a triangle by the same arrow. Method: the image of each vertex is the
vertex plus MOVE; the script checks that the three arrows are equal and that the image triangle does not
meet the arrows' start triangle.
"""

from mhb.figlib import figure  # noqa: E402

# The look of the S23 figures until mhb.figlib lands: vectors 0.8 pt, construction 0.4 pt, curves 1.2 pt,
# one accent colour with a light tint for regions, grey (muted) for construction, ink for the rest.
STYLE = (r"\tikzset{vec/.style={-{Stealth[length=6pt,width=4.6pt]}, line width=0.8pt},"
         r" constr/.style={draw=muted, line width=0.4pt}, curve/.style={line width=1.2pt},"
         r" lbl/.style={inner sep=1.8pt}, panelcap/.style={font=\small, anchor=north}}")

TRI = {"A": (0.0, 0.0), "B": (2.2, 0.3), "C": (0.7, 1.7)}
MOVE = (4.0, -0.5)   # the translation, in cm


ALT = ("A grey triangle ABC on the left and a tinted triangle A prime B prime C prime of the same size and shape "
       "on the right, a little lower. Three parallel arrows of the same length go from A to A prime, from B to B "
       "prime and from C to C prime.")


@figure("s23-same-move", alt=ALT)
def tikz(_canvas) -> str:
    img = {k: (x + MOVE[0], y + MOVE[1]) for k, (x, y) in TRI.items()}
    for k in TRI:
        assert (img[k][0] - TRI[k][0], img[k][1] - TRI[k][1]) == MOVE
    assert min(x for x, _ in img.values()) > max(x for x, _ in TRI.values())
    pts = lambda d: " -- ".join(f"({x:.2f},{y:.2f})" for x, y in d.values()) + " -- cycle"
    out = [
        STYLE,
        rf"\filldraw[fill=muted!12, draw=ink, line width=0.6pt] {pts(TRI)};",
        rf"\filldraw[fill=accent!12, draw=ink, line width=0.6pt] {pts(img)};",
    ]
    for k, (x, y) in TRI.items():
        X, Y = img[k]
        out.append(rf"\draw[vec, accent, shorten <=2pt, shorten >=2pt] ({x:.2f},{y:.2f}) -- ({X:.2f},{Y:.2f});")
    where = {"A": "below left", "B": "below", "C": "above left"}
    where2 = {"A": "below right", "B": "below right", "C": "above right"}
    for k, (x, y) in TRI.items():
        out.append(rf"\node[{where[k]}, lbl] at ({x:.2f},{y:.2f}) {{${k}$}};")
        X, Y = img[k]
        out.append(rf"\node[{where2[k]}, lbl] at ({X:.2f},{Y:.2f}) {{${k}'$}};")
    return "\n".join(out)
