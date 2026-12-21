"""F7, Chapter 13, fig:tstr-two-ways. Normalization and models as two ways to prove that no closed term has type bot.

Each column is a chain of three boxes joined by two arrows, as in Section 13.1: a closed term of type bot, the object
that the method gives it, and the contradiction. Under each column stands an example of the theory in which the proof
of the method is written: second-order arithmetic for the normalization of System T, and ZFC with inaccessible
cardinals for the set model of Lean (Sections 13.3 and 13.4). The program builds both columns from one template and
checks that each chain has three boxes and two steps.
"""

from mhb.figlib import FULL, figure, tint

COLUMNS = [
    ("by normalization",
     [r"\vdash t : \bot", r"t \to^{*} t' \text{ normal}, \ \vdash t' : \bot",
      r"t' = c\,\vec{a}, \ c \text{ a constructor of } \bot"],
     ["conditions 1 and 2", "condition 3"],
     "System T: proof in second-order arithmetic"),
    ("by a model",
     [r"\vdash t : \bot", r"\lBrack t\rBrack \in \lBrack \bot\rBrack", r"\lBrack \bot\rBrack = \emptyset"],
     ["soundness", "the model of $\\bot$"],
     "Lean: proof in ZFC with inaccessibles"),
]
assert all(len(boxes) == 3 and len(steps) == 2 for _, boxes, steps, _ in COLUMNS)

H = 2.45
CW = 2.5
YS = [1.95, 1.25, 0.55]
ALT = ("Two columns. Left, by normalization: a closed term t of type bottom reduces to a closed normal term of type "
       "bottom, which would have a constructor of bottom at its head; there is none. Right, by a model: the term has "
       "a value in the interpretation of bottom, which is the empty set. Under the left column: System T, with the "
       "proof in second-order arithmetic. Under the right column: Lean, with the proof in ZFC with inaccessibles.")


@figure("f7-tstr-two-ways", size=(FULL, H), alt=ALT)
def two_ways(c):
    c.view(0, FULL, 0, H)
    for j, (title, boxes, steps, theory) in enumerate(COLUMNS):
        x0 = 0.05 + j * (CW + 0.2)
        xm = x0 + CW / 2
        col = "series1" if j == 0 else "series2"
        c.text((xm, H - 0.12), title, size="footnotesize", color=col)
        for k, (b, y) in enumerate(zip(boxes, YS)):
            last = k == len(boxes) - 1
            c.rounded_rect(x0, y - 0.17, x0 + CW, y + 0.17, 0.05, color=col, width=0.5,
                           fill=tint(col, 0.88) if last else "white")
            c.label((xm, y), b, pos="center", size="scriptsize", color="ink")
        for s, (ya, yb) in zip(steps, zip(YS, YS[1:])):
            c.arrow((xm, ya - 0.19), (xm, yb + 0.19), color=col, width=0.6)
            c.text((xm + 0.08, (ya + yb) / 2), s, pos="right", size="scriptsize", color="muted")
        c.text((xm, 0.12), theory, size="scriptsize", color="ink")
