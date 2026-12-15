"""S21, Chapter 3, fig:cmb-opening. The 3! = 6 lists of A, B, C as president, secretary and treasurer on the left,
all joined to the one committee {A, B, C} on the right."""

from itertools import permutations

from mhb.figlib import FULL, figure


@figure("s21-cmb-opening", size=(FULL * 0.9, 2.0), alt="Six lists in a column on the left: ABC, ACB, BAC, BCA, CAB and CBA, under the heading president, secretary, treasurer. A line joins each list to one box on the right that holds the committee A, B, C.")
def opening(c):
    lists = ["".join(p) for p in permutations("ABC")]
    assert len(lists) == 6 and len({frozenset(s) for s in lists}) == 1
    dy = 0.3
    top = (len(lists) - 1) * dy / 2
    box = (3.2, 0.0)
    c.rounded_rect(box[0] - 0.55, -0.22, box[0] + 0.55, 0.22, 0.08, color="accent", width=0.8)
    c.label(box, r"\{A, B, C\}", pos="center", size="small")
    c.text((box[0], 0.45), "one committee", pos="center", size="footnotesize")
    c.text((0.0, top + 0.4), "president, secretary, treasurer", pos="center", size="footnotesize")
    for i, s in enumerate(lists):
        y = top - i * dy
        c.label((0.0, y), r"\ ".join(s), pos="center", size="small")
        c.path([(0.45, y), (box[0] - 0.6, 0.0)], color="accent", width=0.6)
