"""S10, Chapter 10, fig:pwr-levels. The order of operations as four steps in boxes, from brackets at the top to
addition and subtraction at the bottom, with arrows between them."""

from mhb.figlib import FULL, figure, tint

W, H, GAP = 4.6, 0.46, 0.22
STEPS = [
    "1. Brackets: work out the inside of ( ) first.",
    "2. Powers, as $3^{2}$ or $(-2)^{3}$.",
    "3. Multiply and divide, from left to right.",
    "4. Add and subtract, from left to right.",
]


@figure("s10-pwr-levels", size=(FULL * 0.8, 2.6), alt="Four boxes one under the other, joined by arrows down: 1, brackets first; 2, powers; 3, multiply and divide from left to right; 4, add and subtract from left to right.")
def levels(c):
    for k, s in enumerate(STEPS):
        y = -k * (H + GAP)
        c.rounded_rect(0, y, W, y + H, r=0.1, color="accent", width=0.9, fill=tint("accent", 0.78 + 0.05 * k))
        c.text((0.15, y + H / 2), s, pos="right", size="small")
        if k:
            c.path([(W / 2, y + H + GAP - 0.02), (W / 2, y + H + 0.02)], color="ink", width=0.7, arrow="->")
