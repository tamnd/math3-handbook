"""F10, Chapter 1, fig:pshf-opening. A list of names that changes from today to tomorrow.

The phone book of a club has four names today: Ann, Bo, Cy and Dee. Tomorrow it learns that Ann and Bo are one
person, so it has three entries. The arrows carry each name of today to its entry of tomorrow. The members are in
the accent color: Ann and Bo today, and the person Ann = Bo and Cy tomorrow. The program checks that the members of
today stay members tomorrow, and it computes the answer to "is x a member?" for each name of today: now, tomorrow or
never. These are the three sieves on the stage "today".
"""

from mhb.figlib import WIDE, figure

TODAY = ["Ann", "Bo", "Cy", "Dee"]
TOMORROW = ["Ann = Bo", "Cy", "Dee"]
GO = {"Ann": 0, "Bo": 0, "Cy": 1, "Dee": 2}          # the restriction from today to tomorrow
MEM_TODAY = {"Ann", "Bo"}
MEM_TOMORROW = {0, 1}

assert all(GO[x] in MEM_TOMORROW for x in MEM_TODAY)  # a subpresheaf: members stay members


def answer(x):
    if x in MEM_TODAY:
        return "now"
    if GO[x] in MEM_TOMORROW:
        return "tomorrow"
    return "never"


ANSWERS = {x: answer(x) for x in TODAY}
assert ANSWERS == {"Ann": "now", "Bo": "now", "Cy": "tomorrow", "Dee": "never"}
assert sorted(set(ANSWERS.values())) == ["never", "now", "tomorrow"]

ALT = ("Two columns of names. Left, today: Ann, Bo, Cy, Dee, with Ann and Bo marked as members. Right, tomorrow: "
       "Ann = Bo, Cy, Dee, with Ann = Bo and Cy marked. Arrows go from Ann and Bo to Ann = Bo, from Cy to Cy and from "
       "Dee to Dee. Beside each name of today stands its answer: now, now, tomorrow, never.")


@figure("f10-pshf-opening", size=(WIDE, 1.9), alt=ALT)
def opening(c):
    ys = [1.5, 1.0, 0.5, 0.0]
    yt = [1.25, 0.5, 0.0]
    for x, y in zip(TODAY, ys):
        col = "accent" if x in MEM_TODAY else "ink"
        c.point((0.0, y), color=col, r=2.0)
        c.text((-0.12, y), x, pos="left", color=col, size="footnotesize")
        c.text((-1.3, y), ANSWERS[x], pos="left", color="muted", size="footnotesize")
    for i, (x, y) in enumerate(zip(TOMORROW, yt)):
        col = "accent" if i in MEM_TOMORROW else "ink"
        c.point((2.0, y), color=col, r=2.0)
        c.text((2.12, y), x, pos="right", color=col, size="footnotesize")
    for x, y in zip(TODAY, ys):
        c.arrow((0.1, y), (1.9, yt[GO[x]]), color="muted")
    c.text((0.0, 1.85), "today", pos="center", size="footnotesize")
    c.text((2.0, 1.85), "tomorrow", pos="center", size="footnotesize")
    c.text((-1.75, 1.85), "member?", pos="center", color="muted", size="footnotesize")
