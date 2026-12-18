"""F5, Chapter 3, fig:prec-ackermann-stack. The stack of the program for A(2, 1) at each step.

Column t is the stack before step t, bottom first, from 2 1 at step 0 to the single number 5 after 14 steps. The
stack is never higher than 5. Each step pops the top two numbers m, n and pushes n + 1 (m = 0), m - 1, 1 (n = 0) or
m - 1, m, n - 1. The program runs the stack (f5kit.ack_stack, after AckStack of examples/F5/prec) and checks the
steps, the height and the value.
"""

from f5kit import ack_stack

from mhb.figlib import FULL, figure, tint

ST = ack_stack(2, 1)
assert len(ST) - 1 == 14 and max(map(len, ST)) == 5 and ST[-1] == [5]
assert ST[:3] == [[2, 1], [1, 2, 0], [1, 1, 1]]
assert [t for t, s in enumerate(ST) if len(s) == 5] == [9, 10] and ST[9] == [0, 0, 0, 1, 0]

ALT = ("Fifteen columns of stacked cells, for the steps 0 to 14, with the bottom of each stack at the bottom. The first "
       "column holds 2, 1; the stacks grow to five cells at steps 9 and 10, holding 0, 0, 0, 1, 0 and 0, 0, 0, 0, 1, and "
       "shrink to the single cell 5 at step 14. The top two cells of each column are tinted.")


@figure("f5-prec-ackermann-stack", size=(FULL, 2.1), alt=ALT)
def stack(c):
    cw, ch, gap = 0.3, 0.3, 0.12
    c.view(-0.5, 15 * (cw + gap) + 0.1, -0.55, 5 * ch + 0.4)
    for t, s in enumerate(ST):
        x = t * (cw + gap)
        for i, v in enumerate(s):
            top = i >= len(s) - 2 and len(s) > 1
            c.path([(x, i * ch), (x + cw, i * ch), (x + cw, (i + 1) * ch), (x, (i + 1) * ch)], closed=True,
                   color="muted", width=0.5, fill=tint("accent", 0.85) if top else (tint("accent", 0.55)
                                                                                   if len(s) == 1 else None))
            c.label((x + cw / 2, (i + 0.5) * ch), str(v), pos="center", size="footnotesize")
        c.label((x + cw / 2, -0.2), str(t), pos="center", size="scriptsize", color="muted")
    c.label((-0.1, -0.2), "t", pos="left", size="scriptsize", color="muted")
    c.label((14 * (cw + gap) + cw / 2, 0.55), "A(2, 1)", pos="above", size="scriptsize", color="accent")
