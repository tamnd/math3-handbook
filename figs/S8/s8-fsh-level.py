"""S8, Chapter 8, fig:fsh-opening, fig:fsh-level, fig:fsh-goals, fig:fsh-gaps and fig:fsh-seesaw.

fig:fsh-opening: (a) four children with 7, 3, 6 and 4 apples; (b) the same 20 apples shared out, 5 each.
fig:fsh-level: (a) towers of 7, 3, 6 and 4 cubes, with the 3 cubes that move ringed, and dashed places where they go;
(b) the towers after the moves, all 5 high, with the moved cubes ringed.
fig:fsh-goals: the goals of 5 games, 2, 0, 3, 1 and 4, with the mean 2 as a dashed line; game 2 has no tower.
fig:fsh-gaps: the towers 7, 3, 6 and 4 against the mean 5: the cells above it (+2, +1) and the gaps below it
(-2, -1).
fig:fsh-seesaw: a ruler from 0 to 10 with weights at 3, 4, 6 and 7; it balances on a wedge at 5.

Method: the mean comes from mean() (exact fractions), and the moves are computed from the heights.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import apple, kid

from s8kit_fsh import check, level, mean, seesaw, towers

KIDS = ["Kim", "Ben", "Mai", "Sam"]
APPLES = [7, 3, 6, 4]


ALT_FSH_OPENING = ("(a) What they picked: four stacks of apples standing on a line, Kim 7, Ben 3, Mai 6 and Sam 4. "
                   "(b) A fair share: the same four names, each with a stack of 5 apples.")


@figure("s8-fsh-opening", size=(FULL, 2.4), panels=2, alt=ALT_FSH_OPENING)
def opening(a, b):
    m = mean(APPLES)
    check("opening", m, 5)
    for cv, counts, cap in ((a, APPLES, "what they picked"), (b, [int(m)] * 4, "a fair share")):
        kid(cv, "normalsize")
        for i, n in enumerate(counts):
            x = i * 1.0
            for j in range(n):
                apple(cv, (x, 0.3 + j * 0.42), s=0.42)
            cv.text((x, -0.05), KIDS[i], pos="below", size="normalsize")
        cv.path([(-0.5, 0), (3.5, 0)], color="ink", width=0.8)
        cv.caption = cap


def moves(heights, target):
    """The kinds of the cells before and after levelling: the cells over the target move to the gaps."""
    extra = [h - target for h in heights]
    give = sum(e for e in extra if e > 0)
    take = -sum(e for e in extra if e < 0)
    check("moves", give, take)
    before, after = [], []
    for h in heights:
        if h > target:
            before.append(["full"] * target + ["moved"] * (h - target))
            after.append(["full"] * target)
        else:
            before.append(["full"] * h + ["ghost"] * (target - h))
            after.append(["full"] * h + ["moved"] * (target - h))
    return before, after


ALT_FSH_LEVEL = ("(a) Towers labelled Kim: 7, Ben: 3, Mai: 6 and Sam: 4. The top 2 cubes of Kim's tower and the top "
                 "cube of Mai's are ringed. Arrows take them to dashed empty places on top of Ben's tower and "
                 "Sam's. (b) Four towers, each labelled 5, reach a dashed line at 5; the moved cubes are ringed on "
                 "Ben's and Sam's.")


@figure("s8-fsh-level", size=(FULL, 2.4), panels=2, alt=ALT_FSH_LEVEL)
def levels(a, b):
    t = int(mean(APPLES))
    before, after = moves(APPLES, t)
    u = 0.42
    for cv in (a, b):
        kid(cv, "normalsize")
    mids, right = towers(a, APPLES, u=u, gap=0.6, names=[f"{k}: {n}" for k, n in zip(KIDS, APPLES)], kinds=before,
                         counts=False)
    # arrows: Kim's top 2 to Ben, Mai's top 1 to Sam
    a.arrow((mids[0] + 0.1, 6.3 * u), (mids[1] - 0.05, 4.6 * u), color="accent", width=0.9)
    a.arrow((mids[2] + 0.1, 5.8 * u), (mids[3] - 0.05, 4.8 * u), color="accent", width=0.9)
    a.caption = "move the ringed cubes"
    _, right = towers(b, [t] * 4, u=u, gap=0.6, names=[f"{k}: {t}" for k in KIDS], kinds=after, counts=False)
    level(b, t * u, -0.25, right + 0.25, "5")
    b.caption = "all the towers are 5 high"


ALT_FSH_GOALS = ("Five places on a line, labelled game 1 to game 5, with towers of 2, 0, 3, 1 and 4 cubes and the "
                 "number over each. Game 2 has only the number 0 and no cubes. A dashed line, labelled mean 2, runs "
                 "across at the height of 2 cubes.")


@figure("s8-fsh-goals", size=(3.4, 1.9), alt=ALT_FSH_GOALS)
def goals(c):
    kid(c, "normalsize")
    g = [2, 0, 3, 1, 4]
    m = mean(g)
    check("goals", m, 2)
    u = 0.42
    _, right = towers(c, g, u=u, gap=0.45, names=[f"game {k}" for k in range(1, 6)])
    level(c, int(m) * u, -0.25, right + 0.25, r"\text{mean } 2")


ALT_FSH_GAPS = ("Four towers of cubes, Kim 7, Ben 3, Mai 6 and Sam 4, with a dashed line labelled mean 5 across "
                "them. Above the line, Kim has 2 cubes marked +2 and Mai 1 cube marked +1. Below it, Ben has 2 "
                "dashed empty places marked minus 2 and Sam 1 marked minus 1.")


@figure("s8-fsh-gaps", size=(3.4, 2.0), alt=ALT_FSH_GAPS)
def gaps(c):
    kid(c, "normalsize")
    t = int(mean(APPLES))
    u = 0.42
    kinds = []
    for h in APPLES:
        kinds.append(["full"] * h if h >= t else ["full"] * h + ["ghost"] * (t - h))
    mids, right = towers(c, APPLES, u=u, gap=0.6, names=KIDS, kinds=kinds, counts=False)
    level(c, t * u, -0.25, right + 0.25, r"\text{mean } 5")
    above = sum(h - t for h in APPLES if h > t)
    below = sum(t - h for h in APPLES if h < t)
    check("gaps", above, below)
    for x, h in zip(mids, APPLES, strict=True):
        d = h - t
        if d > 0:
            c.label((x + u / 2, (t + d / 2) * u), f"+{d}", pos="right", color="accent", size="normalsize", gap=2)
        else:
            c.label((x + u / 2, (h + (-d) / 2) * u), f"-{-d}", pos="right", color="muted", size="normalsize",
                    gap=2)


ALT_FSH_SEESAW = ("A long ruler marked 0 to 10. Four equal square weights sit on it over 3, 4, 6 and 7. Under the "
                  "ruler, a triangle wedge holds it up at 5.")


@figure("s8-fsh-seesaw", size=(FULL, 1.6), alt=ALT_FSH_SEESAW)
def board(c):
    kid(c, "normalsize")
    w = [3, 4, 6, 7]
    check("seesaw", mean(w), 5)
    check("turns", sum(v - 5 for v in w), 0)
    seesaw(c, 0, 10, w, pivot=5, step=0.75)
