"""F1, Chapter 11, fig:number-towers. N inside Z inside Q inside R, with what each step adds.

Four nested boxes, each with its name, a few of its new elements, and the operation or property that the step adds.
The method: the program checks the facts behind the labels on small cases: -3 is not a natural number but 2 - 5 is
an integer; 1/2 is not an integer; no fraction p/q with 1 <= q <= 200 has square 2, so the square root of 2 is not
among the fractions that it can test; and the boxes are nested.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure, style

assert 2 - 5 == -3 and Fr(1, 2).denominator != 1
assert all(Fr(p, q) ** 2 != 2 for q in range(1, 201) for p in range(0, 2 * q + 1))

BOXES = [   # name, (x0, y0, x1, y1), new elements, what the step adds
    (r"\mathbb{N}", (0.0, 0.0, 1.45, 0.55), r"0,\ 1,\ 2,\ 3,\ \dots", ""),
    (r"\mathbb{Z}", (-0.2, -0.2, 2.65, 0.95), r"-1,\ -7", "subtraction"),
    (r"\mathbb{Q}", (-0.4, -0.4, 3.85, 1.35), r"\tfrac12,\ -\tfrac23", "division"),
    (r"\mathbb{R}", (-0.6, -0.6, 5.05, 1.75), r"\sqrt2,\ \pi", "least upper bounds"),
]
for (_, p, _, _), (_, q, _, _) in zip(BOXES, BOXES[1:]):
    assert q[0] < p[0] and q[1] < p[1] and q[2] > p[2] and q[3] > p[3]

ALT = ("Four nested boxes. The inner box is N with 0, 1, 2, 3 and dots. Around it is Z, with -1 and -7 and the words "
       "subtraction. Around that is Q, with 1/2 and -2/3 and the word division. The outer box is R, with the square "
       "root of 2 and pi and the words least upper bounds.")


@figure("f1-number-towers", size=(4.2, 1.9), alt=ALT)
def towers(c):
    for k, (name, (x0, y0, x1, y1), elems, adds) in enumerate(BOXES):
        col = "accent" if k == 0 else "ink"
        c.rounded_rect(x0, y0, x1, y1, 0.08, color=col, width=style.CTRL)
        c.label((x0 + 0.03, y1 - 0.03), name, pos="below right", color=col, gap=1.5)
        if k == 0:
            c.label(((x0 + x1) / 2 + 0.1, (y0 + y1) / 2 - 0.05), elems, pos="center", size="footnotesize")
        else:
            prev = BOXES[k - 1][1]
            xm = (prev[2] + x1) / 2
            c.label((xm, 0.32), elems, pos="center", size="footnotesize")
            c.text((xm, 0.0), adds, pos="center", size="scriptsize", color="muted")
