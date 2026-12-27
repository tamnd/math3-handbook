"""N15, Chapter 6, fig:lvpb-implications. The implications of the solution of the Levi problem.

The program checks that the arrows lead from each of the three statements to each other one.
"""

from mhb.figlib import WIDE, figure

BOX = {1: ("domain of holomorphy", -2.75, 2.1, 1.75), 2: ("holomorphically convex", 2.75, 2.1, 1.75),
       3: ("pseudoconvex", 0, 0, 1.3), 4: ("Levi condition", 0, -1.75, 1.3)}
STEPS = {(1, 2), (2, 1), (1, 3), (3, 2)}


def reach(i):
    seen, new = {i}, {i}
    while new:
        new = {q for (p, q) in STEPS if p in new} - seen
        seen |= new
    return seen


assert all(reach(i) == {1, 2, 3} for i in (1, 2, 3))
assert reach(3) - {3} == {1, 2} and (3, 1) not in STEPS

ALT = ("Four boxes. At the top are the boxes domain of holomorphy and holomorphically convex, with an arrow in both "
       "directions and the note 3.5. Under them in the middle is the box pseudoconvex. An arrow with the note 4.5 goes "
       "from domain of holomorphy down to pseudoconvex. A thick arrow with the note 6.2, 6.3 goes from pseudoconvex up "
       "to holomorphically convex. At the bottom is the box Levi condition, joined with pseudoconvex by a dashed arrow "
       "in both directions with the note 4.7.")


@figure("n15-lvpb-implications", size=(WIDE * 0.95, 2.35), alt=ALT)
def implications(c):
    c.view(-4.7, 4.7, -2.3, 2.7)
    for i, (words, x, y, w) in BOX.items():
        c.rounded_rect(x - w, y - 0.42, x + w, y + 0.42, 0.1, color="muted" if i == 4 else "ink", width=0.8,
                       fill="accent!12" if i < 4 else None)
        c.text((x, y), words, pos="center", size="footnotesize")
    c.arrow((-0.9, 2.1), (0.9, 2.1), color="ink", width=0.9, both=True)
    c.text((0, 2.1), "3.5", pos="above", size="footnotesize", gap=4)
    c.arrow((-2.3, 1.62), (-0.85, 0.5), color="ink", width=0.9)
    c.text((-1.75, 0.95), "4.5", pos="below left", size="footnotesize", gap=3)
    c.arrow((0.85, 0.5), (2.3, 1.62), color="accent", width=2.2)
    c.text((1.75, 0.95), "6.2, 6.3", pos="below right", size="footnotesize", gap=5)
    c.arrow((0, -0.48), (0, -1.27), color="ink", width=0.9, both=True, dash="dashed")
    c.text((0.05, -0.87), "4.7", pos="right", size="footnotesize", gap=5)
