"""F1, Chapter 3, fig:pf-lean-goal. The goal and the hypotheses in the Lean infoview, before and after rcases.

(a) After intro: the context m n : Z, hm : Even m, hn : Even n, and the goal Even (m + n). (b) After rcases on hm
and hn: the context r s : Z and the goal Even (r + r + (s + s)). The program only checks the line counts.
"""

from mhb.figlib import FULL, figure, tint

BEFORE = ["m n : ℤ", "hm : Even m", "hn : Even n"]
AFTER = ["r s : ℤ"]
assert len(BEFORE) == 3 and len(AFTER) == 1

ALT = ("Two panels that look like a window of the Lean editor. (a) Lines: m n colon integers; hm colon Even m; hn colon "
       "Even n; then a turnstile and the goal Even of m plus n. (b) Lines: r s colon integers; then a turnstile and "
       "the goal Even of r plus r plus s plus s.")

LINE = 0.3


def view(c, hyps, goal):
    n = len(hyps) + 1
    top, bot = 0.25, -LINE * (n - 1) - 0.2
    c.rounded_rect(-0.15, bot, 2.4, top, 0.08, color="ink", width=0.6, fill=tint("muted", 0.93))
    for k, h in enumerate(hyps):
        c.label((0, -LINE * k), h, pos="right", size="footnotesize")
    y = -LINE * len(hyps)
    c.segment((-0.15, y + LINE / 2), (2.4, y + LINE / 2), color="muted", width=0.4)
    c.label((0, y), r"\vdash \; " + goal, pos="right", size="footnotesize", color="accent")


@figure("f1-lean-goal-view", size=(FULL, 1.6), panels=2, alt=ALT)
def goal_view(a, b):
    view(a, [r"m \; n : \mathbb{Z}", r"\mathrm{hm} : \mathrm{Even}\; m", r"\mathrm{hn} : \mathrm{Even}\; n"],
         r"\mathrm{Even}\,(m + n)")
    a.caption = "after intro"
    view(b, [r"r \; s : \mathbb{Z}"], r"\mathrm{Even}\,(r + r + (s + s))")
    b.caption = "after rcases"
