"""D14, Chapter 11, fig:pcpg-tester. One constraint of the tester of lem:pcpg-tester: one place in the word a and nine in the added proof."""

from mhb.figlib import FULL, figure, tint

K, SHOWN = 4, 18
IN_WORD = [2]
IN_PROOF = [1, 3, 4, 6, 8, 11, 13, 15, 17]
assert len(IN_WORD) + len(IN_PROOF) == 10 and max(IN_PROOF) < SHOWN

ALT = ("On the left a box with the letter C, the circuit. An arrow goes from it to a row of five small squares at the top, which stand for the constraints. "
       "At the bottom are two rows of cells side by side: four cells with the brace label word a, and a longer row of 18 cells with the brace label added proof, which goes on after three dots. "
       "The middle square of the constraints is coloured. Ten coloured lines go down from it: one ends at a cell of the word a, nine end at cells of the added proof, and these ten cells are coloured. "
       "The lines of the other four constraints are left out.")

W = 0.5


@figure("d14-pcpg-tester", size=(FULL, 1.85), alt=ALT)
def draw(c):
    xa, xp = 1.2, 4.2
    top = (6.9, 3.35)
    cells = [(xa + W * i, i in IN_WORD) for i in range(K)] + [(xp + W * i, i in IN_PROOF) for i in range(SHOWN)]
    assert sum(hot for _, hot in cells) == 10
    for x, hot in cells:
        if hot:
            c.segment((x + W / 2, W + 0.04), (top[0], top[1] - 0.27), color="accent", width=1.0)
        c.polygon([(x, 0), (x + W, 0), (x + W, W), (x, W)], width=0.6, color="ink", fill=tint("accent", 0.6) if hot else "white")
    c.label((xp + W * SHOWN + 0.35, W / 2), r"\cdots", pos="center", size="small")
    c.brace((xa + W * K, -0.12), (xa, -0.12), r"\text{word } a", size="small")
    c.brace((xp + W * SHOWN, -0.12), (xp, -0.12), r"\text{added proof } \pi", size="small")
    for k in range(-2, 3):
        x = top[0] + 1.0 * k
        c.polygon([(x - 0.25, 3.1), (x + 0.25, 3.1), (x + 0.25, 3.6), (x - 0.25, 3.6)], width=1.0, color="accent" if k == 0 else "ink",
                  fill=tint("accent", 0.6) if k == 0 else "white")
    c.label((9.45, 3.35), r"\cdots", pos="center", size="small")
    c.text((9.9, 3.35), "constraints", pos="right", size="small")
    c.rounded_rect(1.2, 2.95, 2.6, 3.75, 0.12, width=1.0, fill=tint("accent", 0.92))
    c.label((1.9, 3.35), "C", pos="center", size="small")
    c.arrow((2.7, 3.35), (4.5, 3.35), width=0.9)
    c.view(0.9, 14.2, -0.85, 3.85)
