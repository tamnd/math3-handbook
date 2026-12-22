"""S8, Chapter 7, fig:mbx-wrap, fig:mbx-guess, fig:mbx-card, fig:mbx-story, fig:mbx-game and fig:mbx-practice.

fig:mbx-wrap: the box wrapped first in "x 3" and then in "+ 4", with 19 outside; then the unwrapping 19, 15, 5.
fig:mbx-guess: guess, check and improve for box x box + box = 90: (a) the table of the guesses 5, 10, 8 and 9 with
their results; (b) the guesses on a number line, closing in on 9.
fig:mbx-card: rectangles 3 cm longer than they are wide, for the widths 4, 6 and 5; the area 40 comes with 5.
fig:mbx-story: the bar of 3 pens at the same price and a notebook of 2, 11 in all.
fig:mbx-game: a round of "Think of a number": the hidden card, "x 2", "+ 5" and 31, and the undoing 31, 26, 13.
fig:mbx-practice: three balances for the exercises: 2 bags and 3 cubes against 11 cubes; 4 bags and 2 cubes
against a bag and 17 cubes; 3 bags and 5 cubes against 2 bags and 11 cubes.

Method: every number comes from the rule of the equation, and check() tests each answer.
"""
from mhb.figlib import FULL, figure, tint
from mhb.figlib.school import kid

from s8kit_mbx import LIGHT, balance, card, check, layers, strip

BOX = r"\mdlgwhtsquare"


def twice(n):
    return n * n + n


ALT_MBX_WRAP = ("Left: three nested squares. The inner one is an empty box, the middle layer is marked times 3, the "
                "outer layer +4, and = 19 is written beside them. Right: 19, an arrow minus 4 (undo + 4) to 15, "
                "then an arrow divided by 3 (undo times 3) to a tinted 5.")


@figure("s8-mbx-wrap", size=(FULL, 2.0), alt=ALT_MBX_WRAP)
def wrap(c):
    kid(c)
    check("wrap", 5 * 3 + 4, 19)
    x0, y0, x1, y1 = layers(c, [r"\times 3", "+ 4"], at=(0, 0))
    c.label((x1 + 0.15, 0), "= 19", pos="right", size="Large")
    # the unwrapping, outside layer first
    xs = [4.6, 6.9, 9.2]
    vals = ["19", "15", "5"]
    for x, v in zip(xs, vals, strict=True):
        card(c, (x, 0), v, w=1.0, h=0.75, fill="white" if v != "5" else LIGHT, size="Large")
    for k, op in enumerate([r"- 4", r"\div 3"]):
        c.arrow((xs[k] + 0.6, 0), (xs[k + 1] - 0.6, 0), color="accent", width=1.2)
        c.label(((xs[k] + xs[k + 1]) / 2, 0.08), op, pos="above", color="accent", gap=2)
        c.text(((xs[k] + xs[k + 1]) / 2, -0.15), ["undo + 4", r"undo $\times$ 3"][k], pos="below", size="small",
               color="muted")


ALT_MBX_GUESS = ("(a) A table with columns guess and result: 5, 30, too small; 10, 110, too big; 8, 72, too small; "
                 "9, 90, right, on a tinted row. (b) A number line from 3 to 11 with guesses numbered 1 to 4 above "
                 "5, 10, 8 and 9, and arrows from each guess to the next; 9 is a filled dot.")


@figure("s8-mbx-guess", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT_MBX_GUESS)
def guess(a, b):
    kid(a)
    kid(b)
    target = 90
    tries = [5, 10, 8, 9]
    res = [twice(g) for g in tries]
    check("guesses", res, [30, 110, 72, 90])
    words = ["too small", "too big", "too small", "right"]
    rows = [("guess", "result", "")] + [(str(g), str(r), w) for g, r, w in zip(tries, res, words, strict=True)]
    xs = [0, 1.4, 2.8]
    for i, row in enumerate(rows):
        y = -i * 0.62
        if i == 0:
            a.polygon([(-0.6, 0.31), (4.4, 0.31), (4.4, -0.31), (-0.6, -0.31)], color=None, fill=LIGHT)
        if i == len(rows) - 1:
            a.polygon([(-0.6, y + 0.31), (4.4, y + 0.31), (4.4, y - 0.31), (-0.6, y - 0.31)], color=None,
                      fill=tint("accent", 0.7))
        for x, t in zip(xs, row, strict=True):
            if i and x == xs[2]:
                a.text((x - 0.35, y), t, pos="right", size="normalsize")
            elif i:
                a.label((x, y), t, pos="center")
            else:
                a.text((x, y), t, pos="center" if t else "right", size="normalsize")
        a.path([(-0.6, y - 0.31), (4.4, y - 0.31)], color="muted", width=0.4)
    a.caption = r"$\mdlgwhtsquare \times \mdlgwhtsquare + \mdlgwhtsquare = 90$"
    # (b) the number line
    lo, hi = 3, 11
    b.path([(lo - 0.4, 0), (hi + 0.4, 0)], color="ink", width=0.8, arrow="->")
    for n in range(lo, hi + 1):
        b.path([(n, -0.1), (n, 0.1)], color="ink", width=0.5)
        b.label((n, -0.1), str(n), pos="below", size="normalsize", gap=1.5)
    heights = [0.8, 1.6, 2.4, 3.2]
    prev = None
    for k, (g, h) in enumerate(zip(tries, heights, strict=True)):
        right = res[k] == target
        b.point((g, 0), r=2.4 if right else 2.0, color="accent", hollow=not right)
        b.path([(g, 0.12), (g, h - 0.12)], color="muted", width=0.4, dash="dashed")
        b.label((g, h), str(k + 1), pos="center", size="normalsize", color="accent")
        b.circle((g, h), 0.24, color="accent", width=0.6)
        if prev is not None:
            b.arrow((prev[0] + (0.26 if g > prev[0] else -0.26), prev[1] + 0.12),
                    (g + (-0.26 if g > prev[0] else 0.26), h - 0.06), color="accent", width=0.7)
        prev = (g, h)
    b.caption = "each guess comes closer"


ALT_MBX_CARD = ("Three rectangles drawn on a grid of 1 cm squares. (a) 4 cm by 7 cm, with 4 times 7 = 28 under it. "
                "(b) 6 cm by 9 cm, with 6 times 9 = 54. (c) 5 cm by 8 cm, shaded darker, with 5 times 8 = 40.")


@figure("s8-mbx-card", size=(FULL, 1.9), panels=3, ratios=(4 + 7, 6 + 9, 5 + 8), alt=ALT_MBX_CARD)
def card_area(a, b, cc):
    for cv, w in ((a, 4), (b, 6), (cc, 5)):
        kid(cv, "normalsize")
        L = w + 3
        u = 0.32
        right = w * L == 40
        cv.polygon([(0, 0), (L * u, 0), (L * u, w * u), (0, w * u)], color="ink", width=0.9,
                   fill=tint("accent", 0.65) if right else LIGHT)
        for i in range(1, L):
            cv.path([(i * u, 0), (i * u, w * u)], color="white", width=0.4)
        for j in range(1, w):
            cv.path([(0, j * u), (L * u, j * u)], color="white", width=0.4)
        cv.label((L * u / 2, 0), f"{L}" + r"\ \text{cm}", pos="below", gap=2)
        cv.label((0, w * u / 2), f"{w}" + r"\ \text{cm}", pos="left", gap=2)
        cv.caption = rf"${w} \times {L} = {w * L}$"
    check("card", [w * (w + 3) for w in (4, 6, 5)], [28, 54, 40])


ALT_MBX_STORY = ("A bar of four parts under a brace marked 11 in all. The first three are equal dashed box parts, "
                 "each labelled pen. The last, shorter part is 2, labelled notebook. On the right: 3 times box + 2 "
                 "= 11.")


@figure("s8-mbx-story", size=(FULL, 1.6), alt=ALT_MBX_STORY)
def story(c):
    kid(c)
    price, note, total = 3, 2, 11
    check("story", 3 * price + note, total)
    u = 0.7
    end = strip(c, [price, price, price, note], [BOX, BOX, BOX, "2"], unit=u, total=r"11\ \text{in all}",
                fills=[LIGHT, LIGHT, LIGHT, "white"], dashed=(0, 1, 2))
    for k, w in enumerate(["pen", "pen", "pen", "notebook"]):
        x = (k * price + (note if k == 3 else price) / 2) * u
        c.text((x, -0.1), w, pos="below", size="normalsize")
    c.label((end + 0.3, 0.35), r"3 \times \mdlgwhtsquare + 2 = 11", pos="right", size="Large")


ALT_MBX_GAME = ("Top row, left to right: I think of a number, a card with a question mark; I double it, times 2; I "
                "add 5, +5; I get 31, a card 31. Bottom row, Ben undoes, from right to left: 31, an arrow minus 5 "
                "to 26, an arrow divided by 2 to 13.")


@figure("s8-mbx-game", size=(FULL, 2.2), alt=ALT_MBX_GAME)
def game(c):
    kid(c)
    n, steps = 13, [("*", 2), ("+", 5)]
    v = [n, n * 2, n * 2 + 5]
    check("game", v[-1], 31)
    xs = [0, 2.6, 5.2, 7.8]
    y = 1.3
    # the hidden card: its back is striped
    c.rounded_rect(-0.55, y - 0.42, 0.55, y + 0.42, 0.1, color="ink", width=0.8, fill=tint("accent", 0.55))
    c.label((0, y), "?", pos="center", size="Large")
    card(c, (xs[1], y), r"\times 2", w=1.1, h=0.84, size="Large")
    card(c, (xs[2], y), "+ 5", w=1.1, h=0.84, size="Large")
    card(c, (xs[3], y), "31", w=1.1, h=0.84, fill=LIGHT, size="Large")
    says = ["I think of a number.", "I double it.", "I add 5.", "I get 31."]
    for k in range(4):
        c.text((xs[k], y + 0.45), says[k], pos="above", size="normalsize")
        if k < 3:
            c.arrow((xs[k] + 0.62, y), (xs[k + 1] - 0.62, y), width=1.0)
    # Ben undoes the steps from right to left
    yb = 0
    back = [str(v[2]), str(v[1]), str(v[0])]
    bx = [xs[3], xs[2] - 0.2, xs[1] - 0.4]
    c.text((xs[0], yb), "Ben undoes:", pos="center", size="normalsize")
    for k, t in enumerate(back):
        c.label((bx[k], yb), t, pos="center", size="Large", color="accent" if k == 2 else "ink")
    for k, op in enumerate(["- 5", r"\div 2"]):
        c.arrow((bx[k] - 0.4, yb), (bx[k + 1] + 0.4, yb), color="accent", width=1.0)
        c.label(((bx[k] + bx[k + 1]) / 2, yb + 0.05), op, pos="above", color="accent", size="normalsize", gap=1.5)


ALT_MBX_PRACTICE = ("Three level balances, (a) to (c), each bag with a question mark. (a) Left: 2 bags and 3 cubes; "
                    "right: 11 cubes. (b) Left: 4 bags and 2 cubes; right: 1 bag and 17 cubes. (c) Left: 3 bags and "
                    "5 cubes; right: 2 bags and 11 cubes.")


@figure("s8-mbx-practice", size=(FULL, 2.7), alt=ALT_MBX_PRACTICE)
def practice(c):
    kid(c)
    # (bags left, cubes left), (bags right, cubes right), the answer
    items = [((2, 3), (0, 11), 4), ((4, 2), (1, 17), 5), ((3, 5), (2, 11), 6)]
    for (bl, cl), (br, cr), ans in items:
        check("practice", bl * ans + cl, br * ans + cr)
    kw = dict(s=0.8, u=0.3, per_row=6, h=1.75, drop=0.95, arm=3.0)
    for k, (left, right, _) in enumerate(items):
        y = -k * 2.75
        balance(c, left, right, at=(0, y), **kw)
        c.text((-6.6, y + 1.25), "(" + "abc"[k] + ")", pos="right")
