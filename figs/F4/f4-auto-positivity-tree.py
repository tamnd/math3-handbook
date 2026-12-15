"""F4, Chapter 7, fig:auto-positivity-tree. The syntax tree of x^2 + |x| + e^y + 1 with the signs of positivity.

Addition associates to the left, so the tree is ((x^2 + |x|) + e^y) + 1. positivity gives the leaves x and y no
sign (there is no hypothesis on them) and the constant 1 the sign > 0. A square and an absolute value are >= 0, and
an exponential is > 0, whatever the sign of the argument. A sum of two terms >= 0 is >= 0; a sum of a term > 0 and a
term >= 0 is > 0. So the root gets > 0, which proves the goal 0 < x^2 + |x| + e^y + 1 (checked on server3 at the pin
of the book, Lean and Mathlib v4.36.0).
"""

from mhb.figlib import FULL, figure, tint

# node: (x, y, label, sign or None, children indices)
NODES = [(2.9, 2.35, "+", ">0"),         # 0 root
         (2.0, 1.75, "+", ">0"),         # 1
         (4.0, 1.75, "1", ">0"),         # 2
         (1.2, 1.15, "+", r"\ge 0"),     # 3
         (3.0, 1.15, "e^{y}", ">0"),     # 4
         (0.6, 0.55, "x^2", r"\ge 0"),   # 5
         (1.8, 0.55, "|x|", r"\ge 0"),   # 6
         (3.0, 0.55, "y", None),         # 7
         (0.6, 0.0, "x", None),          # 8
         (1.8, 0.0, "x", None)]          # 9
EDGES = [(0, 1), (0, 2), (1, 3), (1, 4), (3, 5), (3, 6), (4, 7), (5, 8), (6, 9)]

ALT = ("A tree drawn from the top. The root is a plus with the sign greater than 0. Its children are a plus, greater "
       "than 0, and the constant 1, greater than 0. That plus has the children a plus, at least 0, and e to the y, "
       "greater than 0. The lowest plus has the children x squared, at least 0, and the absolute value of x, at least "
       "0. The leaves x, x and y have no sign.")


@figure("f4-auto-positivity-tree", size=(FULL * 0.9, 2.6), alt=ALT)
def tree(c):
    for a, b in EDGES:
        c.segment(NODES[a][:2], NODES[b][:2], color="muted", width=0.5)
    for x, y, lab, sign in NODES:
        fill = tint("accent", 0.85) if sign else "white"
        c.circle((x, y), 0.17, color="accent" if sign else "muted", width=0.6, fill=fill)
        c.label((x, y), lab, pos="center", size="footnotesize")
        c.label((x + 0.2, y), sign if sign else r"\text{no sign}", pos="right", size="scriptsize",
                color="accent" if sign else "muted")
