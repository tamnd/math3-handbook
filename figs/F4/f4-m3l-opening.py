"""F4, Chapter 11, fig:m3l-opening. Three ties between labels of the handbook and declarations of math3-lean.

The labels, names and files come from lean/book.json of the handbook, the copy of book.json of the commit
58fce46 of math3-lean (tag v0.2.8) that EDITION pins. The exercise exr:eig-commuting has two tied declarations:
its statement in Exercises and its proof in Solutions.
"""

from mhb.figlib import FULL, figure, style, tint


def tt(s):
    return r"\texttt{" + s.replace("_", r"\_") + "}"


# (label, [(Lean name, file)])
TIES = [
    ("def:dot-product", [("Math3.A1.dot", "Math3/A1/Ch01Vectors.lean")]),
    ("thm:rank-nullity-maps", [("Math3.A1.finrank_eq_finrank_ker_add_finrank_range", "Math3/A1/Ch06LinearMaps.lean")]),
    ("exr:eig-commuting", [("Math3.Exercises.A1.EigCommuting", "Math3/Exercises/A1/Ch08Eigenvalues.lean"),
                           ("Math3.Solutions.A1.eigCommuting", "Math3/Solutions/A1/Ch08Eigenvalues.lean")]),
]
assert sum(len(d) for _, d in TIES) == 4

ALT = ("Two columns of boxes. On the left, under the heading handbook, three labels of A1: def:dot-product, "
       "thm:rank-nullity-maps and exr:eig-commuting. On the right, under the heading math3-lean, the Lean "
       "declarations with the same labels, each with its file: Math3.A1.dot, "
       "Math3.A1.finrank_eq_finrank_ker_add_finrank_range, and for the exercise both "
       "Math3.Exercises.A1.EigCommuting and Math3.Solutions.A1.eigCommuting. Lines join each label to its "
       "declarations. At the bottom, an arrow labelled bookexport goes from math3-lean to a box book.json, and an "
       "arrow from book.json goes to the handbook, labelled pinned in EDITION.")


@figure("f4-m3l-opening", size=(FULL, 2.7), aspect="auto", alt=ALT)
def opening(c):
    lx0, lx1, rx0, rx1 = 0.0, 3.0, 4.4, 10.6
    c.text(((lx0 + lx1) / 2, 4.25), r"handbook (Markdown)", size="small", color="ink")
    c.text(((rx0 + rx1) / 2, 4.25), r"math3-lean (Lean)", size="small", color="ink")
    ys = [3.55, 2.65, 1.5]
    for (label, decls), y in zip(TIES, ys):
        c.rounded_rect(lx0, y - 0.22, lx1, y + 0.22, 0.06, color="series1", width=style.CTRL, fill=tint("series1", 0.85))
        c.text(((lx0 + lx1) / 2, y), tt(label), size="scriptsize")
        n = len(decls)
        for k, (name, file) in enumerate(decls):
            yy = y + (0.42 if n == 2 else 0) * (0.5 - k) * 2 * 0.55
            c.rounded_rect(rx0, yy - 0.2, rx1, yy + 0.2, 0.06, color="series3", width=style.CTRL,
                           fill=tint("series3", 0.85))
            c.text((rx0 + 0.1, yy + 0.07), tt(name), pos="right", size="scriptsize")
            c.text((rx0 + 0.1, yy - 0.1), tt(file), pos="right", size="tiny", color="muted")
            c.segment((lx1, y), (rx0, yy), color="ink", width=style.CTRL)
    # book.json and EDITION
    c.rounded_rect(4.0, 0.0, 6.0, 0.5, 0.06, color="ink", width=style.CTRL, fill=tint("muted", 0.9))
    c.text((5.0, 0.25), tt("book.json"), size="scriptsize")
    c.arrow((7.5, 0.95), (6.05, 0.3), color="series3", width=style.CTRL)
    c.text((7.0, 0.42), tt("lake exe bookexport"), pos="right", size="tiny", color="muted")
    c.arrow((3.95, 0.3), (1.5, 1.05), color="series1", width=style.CTRL)
    c.text((0.0, 0.42), r"copied to \texttt{lean/}, pinned in \texttt{EDITION}", pos="right", size="tiny",
           color="muted")
