"""F4, Chapter 7, fig:auto-aesop-search. A best-first search of aesop.

A schematic tree, not the trace of one run. The root goal is first changed by a safe rule (no probability, since the
search never backtracks over it). Two unsafe rules apply to the new goal, with the success probabilities 50% and
25%. The search expands the goal of probability 0.5 first (step 2); no rule proves it, so it fails. Then it expands
the goal of probability 0.25 (step 3), and a safe rule closes it. Since the only goal under the root is proved, the
root is proved.
"""

from mhb.figlib import FULL, figure, tint

ALT = ("A tree of goals drawn from the top. The root goal leads by a safe rule to a goal, marked step 1. Two unsafe rules "
       "lead from it, one with probability 0.5 to a goal on the left, marked step 2, and one with probability 0.25 to "
       "a goal on the right, marked step 3. The left goal is crossed out: no rule proves it. The right goal is closed "
       "by a safe rule, and the path from it to the root is in colour.")


def goal(c, x, y, text, state):
    col = {"ok": "accent", "fail": "muted", "open": "ink"}[state]
    fill = tint("accent", 0.85) if state == "ok" else tint("muted", 0.92)
    c.rounded_rect(x - 0.55, y - 0.16, x + 0.55, y + 0.16, 0.05, color=col, width=0.6, fill=fill)
    c.text((x, y), text, size="scriptsize", color="ink" if state != "fail" else "muted")


def step(c, x, y, n):
    c.circle((x, y), 0.09, color="ink", width=0.4, fill="white")
    c.text((x, y), str(n), size="tiny")


@figure("f4-auto-aesop-search", size=(FULL, 2.55), alt=ALT)
def search(c):
    goal(c, 2.65, 2.3, "goal", "ok")
    goal(c, 2.65, 1.55, "goal after a safe rule", "ok")
    goal(c, 1.3, 0.75, "goal, $p = 0.5$", "fail")
    goal(c, 4.0, 0.75, "goal, $p = 0.25$", "ok")
    c.arrow((2.65, 2.13), (2.65, 1.72), color="accent", width=0.6)
    c.text((2.75, 1.93), "safe rule", pos="right", size="scriptsize")
    c.arrow((2.35, 1.38), (1.5, 0.92), color="ink", width=0.5)
    c.text((1.75, 1.25), "unsafe, 50\\%", pos="left", size="scriptsize")
    c.arrow((2.95, 1.38), (3.8, 0.92), color="accent", width=0.6)
    c.text((3.55, 1.25), "unsafe, 25\\%", pos="right", size="scriptsize")
    c.segment((0.85, 0.6), (1.75, 0.9), color="muted", width=0.6)
    c.text((1.3, 0.38), "no rule proves it: fails", size="scriptsize", color="muted")
    c.arrow((4.0, 0.58), (4.0, 0.25), color="accent", width=0.6)
    c.text((4.1, 0.42), "safe rule", pos="right", size="scriptsize")
    c.text((4.0, 0.1), "proved", size="scriptsize", color="accent")
    step(c, 3.35, 1.55, 1)
    step(c, 0.6, 0.75, 2)
    step(c, 3.3, 0.75, 3)
