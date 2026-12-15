"""S15, Chapter 8, fig:qf-steps (01-qf-formula.md).

The derivation of the quadratic formula as a chain of six equations in boxes, from ax^2 + bx + c = 0 to the formula,
with the name of each step on the arrow between two boxes.
"""
from mhb.figlib import FULL, figure, style

LINES = [
    r"ax^2 + bx + c = 0",
    r"x^2 + \frac{b}{a}x + \frac{c}{a} = 0",
    r"x^2 + \frac{b}{a}x = -\frac{c}{a}",
    r"x^2 + \frac{b}{a}x + \frac{b^2}{4a^2} = \frac{b^2}{4a^2} - \frac{c}{a}",
    r"\left(x + \frac{b}{2a}\right)^2 = \frac{b^2 - 4ac}{4a^2}",
    r"x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}",
]
STEPS = ["divide by $a$", "move the constant", "add the square of half", "write the square", "take the square root"]
assert len(STEPS) == len(LINES) - 1
W, H, GAP = 5.4, 0.55, 0.34


@figure("s15-qf-steps", size=(FULL, 3.6), alt="A column of six boxes joined by downward arrows. The boxes hold the equations: ax squared + bx + c = 0; x squared + (b/a)x + c/a = 0; x squared + (b/a)x = -c/a; the same with b squared over 4a squared added to both sides; (x + b/2a) squared = (b squared - 4ac)/4a squared; and the formula x = (-b plus or minus the root of b squared - 4ac)/2a. The arrows are labelled divide by a, move the constant, add the square of half, write the square, and take the square root.")
def steps(c):
    for i, line in enumerate(LINES):
        y = -i * (H + GAP)
        last = i == len(LINES) - 1
        c.region([(-W / 2, y - H / 2), (W / 2, y - H / 2), (W / 2, y + H / 2), (-W / 2, y + H / 2)], color="accent", k=0.75 if last else 0.93, edge=None)
        c.rounded_rect(-W / 2, y - H / 2, W / 2, y + H / 2, 0.08, color="accent", width=style.VECTOR)
        c.label((0, y), line, pos="center", size="small")
        if not last:
            c.path([(0, y - H / 2), (0, y - H / 2 - GAP)], arrow="->")
            c.text((0.12, y - H / 2 - GAP / 2), STEPS[i], pos="right", size="scriptsize", color="muted")
