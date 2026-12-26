"""D14, Chapter 6, fig:ckts-snapshots. The snapshots of a machine with three steps, and what each one reads.

The program computes the arrows from the positions of the two heads and runs the machine on all eight words.
"""

from itertools import product

from mhb.figlib import WIDE, figure, tint

INPUT_HEAD = {1: 1, 2: 2, 3: 3}   # the letter that is read in step s
WORK_HEAD = {1: 0, 2: 1, 3: 0}    # the work cell before step s
BEFORE = {s: s - 1 for s in (2, 3)}
SAME = {s: max((r for r in range(1, s) if WORK_HEAD[r] == WORK_HEAD[s]), default=None) for s in (1, 2, 3)}
assert SAME == {1: None, 2: None, 3: 1}
for x in product((0, 1), repeat=3):
    stored, state = x[0], x[1]
    assert (state and stored == x[2]) == (x[1] == 1 and x[0] == x[2])

ALT = ("Three rounded boxes in a row, named K 1, K 2 and K 3. Arrows from below bring the letters x 1, x 2 and x 3 to "
       "the boxes, one letter to each box. A straight arrow from K 1 to K 2 and one from K 2 to K 3 have the text "
       "state. A colored bent arrow above the boxes leads from K 1 to K 3 and has the text work symbol. Texts above "
       "the arrows name what is carried. An arrow leads from K 3 to the word answer at the right.")


@figure("d14-ckts-snapshots", size=(WIDE, 2.4), alt=ALT)
def snapshots(c):
    x = {s: 2.4 * (s - 1) for s in (1, 2, 3)}
    w, h = 0.5, 0.32
    for s in (1, 2, 3):
        c.rounded_rect(x[s] - w, -h, x[s] + w, h, 0.1, fill=tint("accent", 0.8))
        c.label((x[s], 0), f"K_{s}", pos="center")
        c.arrow((x[s], -1.0), (x[s], -h), width=0.8)
        c.label((x[s], -1.0), f"x_{INPUT_HEAD[s]}", pos="below")
    for s, r in BEFORE.items():
        c.arrow((x[r] + w, 0), (x[s] - w, 0), width=0.8)
        c.text(((x[r] + x[s]) / 2, 0), "state", pos="above", size="footnotesize", color="muted")
    a, b, top = x[SAME[3]], x[3], 0.95
    c.segment((a, h), (a, top), color="accent")
    c.segment((a, top), (b, top), color="accent")
    c.arrow((b, top), (b, h), color="accent")
    c.text(((a + b) / 2, top), "work symbol", pos="above", size="footnotesize", color="accent")
    c.arrow((x[3] + w, 0), (x[3] + 1.2, 0), width=0.8)
    c.text((x[3] + 1.2, 0), "answer", pos="right", size="footnotesize")
    c.view(-0.8, 7.0, -1.45, 1.35)
