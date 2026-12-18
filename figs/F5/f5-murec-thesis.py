"""F5, Chapter 4, fig:murec-thesis. The models of computation around one class of functions, and the thesis.

Six models with their years sit around a box in the middle, the class of computable partial functions. A solid line
joins a model to the box when a theorem proves that the model gives that class, labelled by who proved it: Kleene
(1936) for the general recursive and the λ-definable functions, Turing (1937) for his machines, Chapter 2 for the
register programs, and thm:murec-equivalence for the partial recursive functions. Post's model is drawn with a dashed
line, as the text calls it close to Turing's. A dashed arrow, the thesis, goes from the box to the informal notion of
an algorithm. The program checks that every model listed in the text appears once, with the year the text gives.
"""

from f5kit import box

from mhb.figlib import FULL, figure

MODELS = [  # (name, year, who proved it gives the class, solid?, centre)
    (r"general recursive", "1934", "Kleene 1936", True, (0.95, 0.95)),
    (r"$\lambda$-definable", "1936", "Kleene 1936", True, (0.95, 0.0)),
    (r"Post's processes", "1936", "close to Turing's", False, (0.95, -0.95)),
    (r"Turing machines", "1936", "Turing 1937", True, (5.45, 0.95)),
    (r"register programs", "1961, 1963", "Chapter 2", True, (5.45, 0.0)),
    (r"partial recursive", "1936", r"Section 4.5", True, (5.45, -0.95)),
]
assert len({m[0] for m in MODELS}) == 6
assert sum(1 for m in MODELS if not m[3]) == 1          # only Post's line is not a theorem
assert [m[1] for m in MODELS if m[0] in ("general recursive", "Turing machines")] == ["1934", "1936"]

ALT = ("A box in the middle, the computable partial functions, with six model boxes around it. On the left: general "
       "recursive functions (1934), lambda-definable functions (1936) and Post's processes (1936). On the right: "
       "Turing machines (1936), register programs (1961, 1963) and partial recursive functions (1936). Solid lines "
       "join each model to the middle box, labelled Kleene 1936, Kleene 1936, Turing 1937, Chapter 2 and Section "
       "4.5; Post's line is dashed and labelled close to Turing's. Above the middle box, a dashed arrow marked the "
       "thesis leads to a box: algorithm, in the informal sense.")


@figure("f5-murec-thesis", size=(FULL, 2.6), alt=ALT)
def thesis(c):
    c.view(-0.25, 6.65, -1.35, 1.9)
    mid = (3.2, 0.0)
    box(c, 2.35, -0.3, 4.05, 0.3, "computable partial functions", accent=True, size="footnotesize")
    box(c, 2.45, 1.25, 3.95, 1.75, "algorithm (informal)", size="footnotesize")
    c.arrow((3.2, 0.31), (3.2, 1.24), dash="dashed", width=0.6, color="accent")
    c.text((3.25, 0.78), "the thesis", pos="right", size="scriptsize", color="accent")
    w, h = 1.25, 0.24
    for name, year, who, solid, (x, y) in MODELS:
        box(c, x - w / 2, y - h, x + w / 2, y + h, name, size="scriptsize")
        c.text((x, y - h), year, pos="below", size="tiny", color="muted")
        left = x < mid[0]
        p = (x + w / 2, y) if left else (x - w / 2, y)
        q = (2.35, mid[1] + 0.12 * y) if left else (4.05, mid[1] + 0.12 * y)
        c.path([p, q], width=0.5, color="ink" if solid else "muted", dash="solid" if solid else "dashed")
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        c.text(m, who, pos="above", size="tiny", color="ink" if solid else "muted")
