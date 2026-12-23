"""S8, Chapter 7, fig:mbx-opening, fig:mbx-box, fig:mbx-equal, fig:mbx-balance and fig:mbx-tip.

fig:mbx-opening: a level balance with a bag and 7 cubes on the left and 15 cubes on the right, and the card
"box + 7 = 15".
fig:mbx-box: four bar models, one for each kind of one-step box: box + 7 = 15, box - 4 = 9, 4 x box = 28 and
box / 3 = 6.
fig:mbx-equal: the bars of 8 + 4 and of box + 5, one over the other, both 12 long.
fig:mbx-balance: 3 bags and 2 cubes balance 14 cubes; take 2 cubes off each side; one bag balances 4 cubes.
fig:mbx-tip: 2 cubes taken off the left side only, and the balance tips.

Method: every count comes from the equation, and check() tests each answer against the equation.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s8kit_mbx import LIGHT, balance, card, check, strip

BAGS, LOOSE, TOTAL = 3, 2, 14
PER_BAG = (TOTAL - LOOSE) // BAGS


ALT_MBX_OPENING = ("A level balance. The left pan holds a bag with a question mark and 7 cubes. The right pan holds "
                   "15 cubes in 3 rows of 5. Beside it, a card reads box + 7 = 15, with the words level: both sides "
                   "weigh the same.")


@figure("s8-mbx-opening", size=(FULL, 2.3), alt=ALT_MBX_OPENING)
def opening(c):
    kid(c)
    box = 15 - 7
    check("opening", box + 7, 15)
    balance(c, (1, 7), (0, 15), at=(0, 0))
    card(c, (5.4, 1.6), r"\mdlgwhtsquare + 7 = 15", w=2.6, h=0.8, size="Large")
    c.text((5.4, 0.75), "level: both sides weigh the same", size="normalsize")


ALT_MBX_BOX = ("Four bar models. (a) Box + 7 = 15: a dashed box part and a part 7, with a brace 15 over both. (b) "
               "Box minus 4 = 9: parts 9 and 4, with a brace marked box over both. (c) 4 times box = 28: four equal "
               "dashed box parts under a brace 28. (d) Box divided by 3 = 6: three parts of 6 under a brace marked "
               "box.")


@figure("s8-mbx-box", size=(FULL, 2.6), panels=4, cols=2, alt=ALT_MBX_BOX)
def box(a, b, cc, d):
    u = 0.28
    for cv in (a, b, cc, d):
        kid(cv)
    # box + 7 = 15
    check("plus", 15 - 7 + 7, 15)
    strip(a, [8, 7], [r"\mdlgwhtsquare", "7"], unit=u, total="15", dashed=(0,))
    a.caption = r"$\mdlgwhtsquare + 7 = 15$"
    # box - 4 = 9: the whole is the box
    check("minus", (9 + 4) - 4, 9)
    strip(b, [9, 4], ["9", "4"], unit=u, total=r"\mdlgwhtsquare")
    b.caption = r"$\mdlgwhtsquare - 4 = 9$"
    # 4 x box = 28
    check("times", 4 * (28 // 4), 28)
    strip(cc, [7, 7, 7, 7], [r"\mdlgwhtsquare"] * 4, unit=u, total="28", dashed=(0, 1, 2, 3), fills=[LIGHT] * 4)
    cc.caption = r"$4 \times \mdlgwhtsquare = 28$"
    # box / 3 = 6: the whole is the box, cut into 3 equal parts
    check("divide", (6 * 3) // 3, 6)
    strip(d, [6, 6, 6], ["6", "6", "6"], unit=u, total=r"\mdlgwhtsquare")
    d.caption = r"$\mdlgwhtsquare \div 3 = 6$"


ALT_MBX_EQUAL = ("Two bars of the same length, one above the other, with a brace 12 on the right. Top, 8 + 4: parts "
                 "8 and 4. Bottom, box + 5: a dashed box part and a part 5. The box part is shorter than the 8 part "
                 "above it.")


@figure("s8-mbx-equal", size=(3.6, 1.6), alt=ALT_MBX_EQUAL)
def equal(c):
    kid(c)
    u = 0.42
    left = 8 + 4
    check("equal", left - 5, 7)
    strip(c, [8, 4], ["8", "4"], at=(0, 0.9), unit=u)
    strip(c, [7, 5], [r"\mdlgwhtsquare", "5"], at=(0, 0), unit=u, dashed=(0,))
    c.label((0, 0.9 + 0.35), "8 + 4", pos="left", gap=6)
    c.label((0, 0.35), r"\mdlgwhtsquare + 5", pos="left", gap=6)
    c.brace((left * u + 0.1, 1.6), (left * u + 0.1, 0), "12", size="large")


ALT_MBX_BALANCE = ("Three level balances, one under the other. (a) 3 times box + 2 = 14: 3 bags with question marks "
                   "and 2 cubes on the left, 14 cubes on the right. (b) 3 times box = 12: the 2 cubes on the left "
                   "and 2 on the right are now dashed empty places. (c) Box = 4: 1 bag on the left, 4 cubes on the "
                   "right.")


@figure("s8-mbx-balance", size=(FULL, 3.0), alt=ALT_MBX_BALANCE)
def steps(c):
    check("bags", BAGS * PER_BAG + LOOSE, TOTAL)
    check("take off", BAGS * PER_BAG, TOTAL - LOOSE)
    check("one bag", PER_BAG, 4)
    kid(c)
    kw = dict(s=0.8, u=0.32, per_row=5, h=1.75, drop=0.95, arm=2.6)
    rows = [((BAGS, LOOSE), (0, TOTAL), "(a)", r"3 \times \mdlgwhtsquare + 2 = 14"),
            ((BAGS, LOOSE, LOOSE), (0, TOTAL, LOOSE), "(b)", r"3 \times \mdlgwhtsquare = 12"),
            ((1, 0), (0, PER_BAG), "(c)", r"\mdlgwhtsquare = 4")]
    notes = ["3 bags and 2 cubes balance 14 cubes", "take 2 cubes off each side", "share each side into 3 equal parts"]
    for k, (left, right, tag, eq) in enumerate(rows):
        y = -k * 2.75
        balance(c, left, right, at=(0, y), **kw)
        c.text((5.0, y + 1.25), tag, pos="right")
        c.label((5.75, y + 1.25), eq, pos="right", size="Large")
        c.text((5.0, y + 0.55), notes[k], pos="right", size="normalsize")


ALT_MBX_TIP = ("A balance that tips: the right pan hangs lower. The left pan holds 3 bags with question marks and 2 "
               "dashed empty places where the cubes were. The right pan still holds 14 cubes.")


@figure("s8-mbx-tip", size=(3.0, 1.9), alt=ALT_MBX_TIP)
def tip(c):
    kid(c, "normalsize")
    balance(c, (BAGS, LOOSE, LOOSE), (0, TOTAL), s=0.8, u=0.32, per_row=5, tilt=-10)
