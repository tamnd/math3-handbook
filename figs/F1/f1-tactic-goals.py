"""F1, Chapter 12, fig:tactic-goals. How intro, apply and rcases change the context and the goal.

Each panel shows a small infoview before the tactic (top) and the goals after it (below the arrow, one box for each goal, as\nthe infoview lists them). (a) intro h turns the goal
P -> Q into the hypothesis h : P and the goal Q. (b) apply Odd.mul turns the goal Odd (m * n) into the two goals
Odd m and Odd n. (c) rcases h with h1 | h2 turns h : P or Q into two goals, one with h1 : P and one with h2 : Q. The
method: the program checks the number of goals after each tactic against the shape of the statement.
"""

from mhb.figlib import FULL, figure, tint

PANELS = [
    ("intro h", ([], r"P \to Q"), [([r"\mathrm{h} : P"], "Q")]),
    ("apply Odd.mul", ([r"m \; n : \mathbb{Z}"], r"\mathrm{Odd}\,(m * n)"),
     [([], r"\mathrm{Odd}\; m"), ([], r"\mathrm{Odd}\; n")]),
    ("rcases h with h1 | h2", ([r"\mathrm{h} : P \lor Q"], "R"), [([r"\mathrm{h1} : P"], "R"), ([r"\mathrm{h2} : Q"], "R")]),
]
# intro leaves one goal; Odd.mul has two hypotheses; an "or" has two sides.
assert [len(after) for _, _, after in PANELS] == [1, 2, 2]

ALT = ("Three panels, each with a box at the top, a downward arrow marked with a tactic, and one or two boxes below it, "
       "one for each goal. In each box the hypotheses are above a line and the goal is below it. (a) intro h: the goal P "
       "implies Q becomes the hypothesis h : P with the goal Q. (b) apply Odd.mul: the goal Odd (m times n) becomes "
       "two goals, Odd m and Odd n. (c) rcases h with h1 | h2: the hypothesis h : P or Q with goal R becomes two "
       "boxes, h1 : P with goal R, and h2 : Q with goal R.")

L = 0.28


def state(c, x, y, w, hyps, goal):
    n = max(len(hyps), 0) + 1
    top, bot = y + 0.2, y - L * (n - 1) - 0.2
    c.rounded_rect(x, bot, x + w, top, 0.06, color="ink", width=0.5, fill=tint("muted", 0.93))
    for j, h in enumerate(hyps):
        c.label((x + 0.1, y - L * j), h, pos="right", size="footnotesize")
    gy = y - L * len(hyps)
    if hyps:
        c.segment((x, gy + L / 2), (x + w, gy + L / 2), color="muted", width=0.4)
    c.label((x + 0.1, gy), r"\vdash \; " + goal, pos="right", size="footnotesize", color="accent")
    return bot


@figure("f1-tactic-goals", size=(FULL, 2.4), panels=3, share=True, alt=ALT)
def tactic_goals(*cs):
    for c, (tactic, (hyps, goal), after) in zip(cs, PANELS):
        bot = state(c, 0.0, 0.0, 2.2, hyps, goal)
        y2 = -1.25
        c.arrow((0.3, bot - 0.05), (0.3, y2 + 0.3), color="muted", width=0.6)
        c.text((0.4, (bot + y2 + 0.25) / 2), r"\texttt{" + tactic.replace("|", r"\textbar{}") + "}", pos="right",
               size="scriptsize")
        for hyps2, goal2 in after:
            y2 = state(c, 0.0, y2, 2.2, hyps2, goal2) - 0.3
