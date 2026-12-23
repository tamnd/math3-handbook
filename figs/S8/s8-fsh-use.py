"""S8, Chapter 8, fig:fsh-missing, fig:fsh-jumps, fig:fsh-pocket, fig:fsh-game and fig:fsh-practice.

fig:fsh-missing: Kim's test scores 6, 8 and 5, and a dashed fourth tower of 9 that makes the mean 7.
fig:fsh-jumps: Kim's 3 long jumps, 105, 115 and 110 cm, and Ben's 4 jumps, 100, 110, 95 and 115 cm, as dots over
two lines from 90 to 120 cm, with a wedge at each mean (110 and 105).
fig:fsh-pocket: the pocket money of 5 children, 2, 2, 3, 3 and 40, and the mean 10 as a dashed line.
fig:fsh-game: a round of "Make the mean": the die shows 6, the hand is 2, 9, 5, 10 and 4, and the cards 9, 5 and 4
are chosen; their mean is 6.
fig:fsh-practice: (a) towers of 5, 9, 2 and 8; (b) towers of 3, 7, 5, 6 and 4.

Method: every mean comes from mean() (exact fractions), and check() tests it.
"""
from mhb.figlib import FULL, figure, tint
from mhb.figlib.school import die, kid

from s8kit_fsh import FULL_CELL, LIGHT, card, cell, check, level, mean, towers


ALT_FSH_MISSING = ("Towers of cubes labelled test 1 to test 4. Test 1 has 6 cubes, test 2 has 8 and test 3 has 5, "
                   "with the number over each. Test 4 is a tall tower of dashed empty places with a question mark "
                   "on top. A dashed line labelled mean 7 runs across.")


@figure("s8-fsh-missing", size=(3.2, 2.2), alt=ALT_FSH_MISSING)
def missing(c):
    kid(c, "normalsize")
    known, target = [6, 8, 5], 7
    x = target * 4 - sum(known)
    check("missing", x, 9)
    check("mean", mean(known + [x]), target)
    u = 0.36
    kinds = [["full"] * h for h in known] + [["ghost"] * x]
    mids, right = towers(c, known + [x], u=u, gap=0.55, names=["test 1", "test 2", "test 3", "test 4"],
                         kinds=kinds, counts=False)
    for xm, h in zip(mids[:3], known, strict=True):
        c.label((xm, h * u), str(h), pos="above", size="normalsize", gap=1.5)
    c.label((mids[3], x * u), "?", pos="above", size="large", gap=1.5)
    level(c, target * u, -0.25, right + 0.25, r"\text{mean } 7")


ALT_FSH_JUMPS = ("Two number lines from 90 to 120 cm, one above the other. Kim, 3 jumps: dots at 105, 110 and 115, "
                 "and a wedge labelled mean 110 above 110. Ben, 4 jumps: dots at 95, 100, 110 and 115, and a wedge "
                 "labelled mean 105 above 105.")


@figure("s8-fsh-jumps", size=(FULL, 1.9), alt=ALT_FSH_JUMPS)
def jumps(c):
    kid(c, "normalsize")
    rows = [("Kim", [105, 115, 110], 110), ("Ben", [100, 110, 95, 115], 105)]
    lo, hi, s = 90, 120, 0.3
    for k, (name, js, want) in enumerate(rows):
        m = mean(js)
        check(name, m, want)
        y = -k * 1.9
        c.path([(0, y), ((hi - lo) * s + 0.3, y)], color="ink", width=0.8, arrow="->")
        for v in range(lo, hi + 1, 5):
            c.path([((v - lo) * s, y - 0.1), ((v - lo) * s, y + 0.1)], color="ink", width=0.5)
            c.label(((v - lo) * s, y - 0.1), str(v), pos="below", size="small", gap=1.2)
        for j in js:
            c.point(((j - lo) * s, y + 0.3), r=3.0, color="accent")
        xm = float(m - lo) * s
        c.polygon([(xm, y + 0.52), (xm - 0.18, y + 1.0), (xm + 0.18, y + 1.0)], color="ink", width=0.5,
                  fill=tint("accent", 0.85))
        c.label((xm, y + 1.0), rf"\text{{mean }} {m}", pos="above", size="normalsize", gap=1.2)
        c.text((-0.3, y + 0.25), f"{name}, {len(js)} jumps", pos="left", size="normalsize")
    c.text(((hi - lo) * s + 0.4, -1.9 - 0.1), "cm", pos="right", size="small")


ALT_FSH_POCKET = ("Five bars for the children A to E, with the amounts 2, 2, 3, 3 and 40 written on top. The first "
                  "four bars are very short and bar E is very tall. A dashed line labelled mean 10 runs across, "
                  "well above the four short bars.")


@figure("s8-fsh-pocket", size=(3.6, 2.2), alt=ALT_FSH_POCKET)
def pocket(c):
    kid(c, "normalsize")
    money = [2, 2, 3, 3, 40]
    m = mean(money)
    check("pocket", m, 10)
    u = 0.09
    w, gap = 0.55, 0.4
    for i, v in enumerate(money):
        x = i * (w + gap)
        c.polygon([(x, 0), (x + w, 0), (x + w, v * u), (x, v * u)], color="ink", width=0.5, fill=FULL_CELL)
        c.label((x + w / 2, v * u), f"{v}", pos="above", size="normalsize", gap=1.5)
        c.text((x + w / 2, -0.05), "ABCDE"[i], pos="below", size="normalsize")
    right = 5 * (w + gap) - gap
    c.path([(-0.2, 0), (right + 0.2, 0)], color="ink", width=0.8)
    level(c, float(m) * u, -0.2, right + 0.2, r"\text{mean } 10")


ALT_FSH_GAME = ("Left: a die showing 6, labelled target. Middle: five cards in a row, 2, 9, 5, 10 and 4, labelled "
                "the hand: choose 3 cards; the cards 9, 5 and 4 are ringed. Right: (9 + 5 + 4) divided by 3 = 6.")


@figure("s8-fsh-game", size=(FULL, 1.7), alt=ALT_FSH_GAME)
def game(c):
    kid(c)
    target = 6
    hand = [2, 9, 5, 10, 4]
    pick = [9, 5, 4]
    check("game", mean(pick), target)
    die(c, target, at=(0, 0), size=1.1)
    c.text((0, -0.65), "target", pos="below", size="normalsize")
    x0 = 2.4
    for i, v in enumerate(hand):
        x = x0 + i * 1.0
        chosen = v in pick
        card(c, (x, 0.55), str(v), fill=LIGHT if chosen else "white")
        if chosen:
            c.rounded_rect(x - 0.48, 0.55 - 0.63, x + 0.48, 0.55 + 0.63, 0.1, color="accent", width=1.4)
    c.text((x0 + 2.0, -0.25), "the hand: choose 3 cards", pos="below", size="normalsize")
    c.label((x0 + 5.0, 0.55), r"(9 + 5 + 4) \div 3 = 6", pos="right", size="large")


ALT_FSH_PRACTICE = ("Towers of cubes standing on a line, with the number of cubes over each. (a) Four towers: A 5, "
                    "B 9, C 2 and D 8. (b) Five towers: P 3, Q 7, R 5, S 6 and T 4.")


@figure("s8-fsh-practice", size=(FULL, 1.9), panels=2, alt=ALT_FSH_PRACTICE)
def practice(a, b):
    kid(a, "normalsize")
    kid(b, "normalsize")
    pa, pb = [5, 9, 2, 8], [3, 7, 5, 6, 4]
    check("a", mean(pa), 6)
    check("b", mean(pb), 5)
    towers(a, pa, u=0.32, gap=0.4, names=["A", "B", "C", "D"])
    a.caption = "four towers"
    towers(b, pb, u=0.32, gap=0.4, names=["P", "Q", "R", "S", "T"])
    b.caption = "five towers"
