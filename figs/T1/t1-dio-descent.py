"""T1, Chapter 9, fig:dio-descent. The staircase that infinite descent would build.

A schematic: a solution with z_0 gives a solution with a smaller positive z_1, which gives a smaller z_2, and so on.
The steps go down by at least 1 each time, so they reach the floor z = 1 after at most z_0 - 1 steps, and the next
step has nowhere to go. The heights are illustrative only; the program checks that they fall.
"""

from mhb.figlib import WIDE, figure

H = [9.0, 6.6, 4.8, 3.4, 2.3, 1.5, 1.0]
assert all(H[i] > H[i + 1] for i in range(len(H) - 1))

ALT = ("A staircase falling from left to right. The steps are labelled z_0, z_1, z_2 and so on, each lower than the "
       "one before. A dashed line at height 1 marks the least positive integer. The last step, z_k, reaches just up "
       "to it, and the words no smaller positive z stand to its right.")


@figure("t1-dio-descent", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.8, 8.6, -0.9, 10.2)
    c.segment((-0.3, 0.4), (8.3, 0.4), color="muted", width=0.5)
    c.segment((-0.3, 1.0), (8.3, 1.0), color="muted", width=0.5, dash="dashed")
    c.text((-0.3, 1.0), "z = 1", pos="left", size="scriptsize", color="muted")
    names = ["z_0", "z_1", "z_2", "z_3", "", "", "z_k"]
    for i, h in enumerate(H):
        c.region([(i, 0.4), (i + 0.9, 0.4), (i + 0.9, h), (i, h)], color="accent", k=0.25, edge="accent")
        if names[i]:
            c.label((i + 0.45, h), names[i], pos="above", size="scriptsize")
    c.text((4.9, 3.4), "...", size="scriptsize")
    c.text((7.95, 3.0), "no smaller", size="scriptsize", color="accent")
    c.text((7.95, 2.3), "positive z", size="scriptsize", color="accent")
