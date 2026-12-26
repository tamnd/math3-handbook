"""F9, Chapter 9, fig:itma-two-step. Three conditions p and the elements a_0, a_1, a_2 of the second poset over them."""

from mhb.figlib import FULL, figure, tint

CONDS = [({}, r"\emptyset"), ({0: 1, 2: 0}, r"\{(0,1),(2,0)\}"), ({0: 1, 1: 1, 2: 0}, r"\{(0,1),(1,1),(2,0)\}")]
XS = [1.5, 5.2, 9.4]
state = [["open" if n not in p else "in" if p[n] else "out" for n in range(3)] for p, _ in CONDS]
assert state == [["open"] * 3, ["in", "open", "out"], ["in", "in", "out"]]

ALT = ("Three vertical lines stand over three conditions p on a horizontal line, from the weakest at the left to the "
       "strongest at the right. Each has places for a_0, a_1 and a_2. Over the empty condition there are three open "
       "circles. Over the second condition a_0 is a filled point, a_1 is an open circle and a_2 is a cross. Over the "
       "third condition a_0 and a_1 are filled points and a_2 is a cross.")


@figure("f9-itma-two-step", size=(FULL * 0.95, 2.1), alt=ALT)
def two_step(c):
    c.segment((0.2, 0), (11.6, 0), color="ink", width=0.8)
    c.label((11.7, 0), r"\mathbb{P}", pos="right", size="footnotesize")
    for n in range(3):
        c.label((0.1, 0.9 + 0.95 * n), rf"a_{n}", pos="left", size="footnotesize")
    for x, (p, name), row in zip(XS, CONDS, state):
        c.segment((x, 0), (x, 3.2), color="muted", width=0.6)
        c.segment((x, -0.08), (x, 0.08), color="ink", width=0.8)
        c.label((x, -0.4), name, pos="center", size="footnotesize")
        for n, what in enumerate(row):
            y = 0.9 + 0.95 * n
            if what == "in":
                c.point((x, y), r=3.4, color="accent")
                c.label((x + 0.18, y), rf"(p, \check{{a}}_{n})", pos="right", size="scriptsize", color="accent")
            elif what == "open":
                c.point((x, y), r=3.4, hollow=True)
            else:
                h = 0.13
                c.segment((x - h, y - h), (x + h, y + h), color="ink", width=1.2)
                c.segment((x - h, y + h), (x + h, y - h), color="ink", width=1.2)
    for a, b in zip(XS, XS[1:]):
        c.segment((a + 0.9, -1.0), (b - 0.9, -1.0), color="muted", width=0.7, arrow="->")
    c.text(((XS[0] + XS[1]) / 2, -1.05), "stronger", pos="below", size="scriptsize", color="muted")
