"""F5, Chapter 7, fig:rice-pcp. An instance of the Post correspondence problem with four dominoes and its match.

The dominoes are a/ab, b/ca, ca/a and abc/c (f5rice.SMALL). The program finds the shortest match with
f5rice.search, checks that it is 1, 2, 3, 1, 4 and spells abcaaabc on both sides, and checks that the first three
dominoes have no match of up to 30 dominoes, as the letter count of the text proves for every length.
"""

from f5rice import SMALL, search, spell

from mhb.figlib import FULL, figure, tint

SOL = search(SMALL)
assert [i + 1 for i in SOL] == [1, 2, 3, 1, 4]
TOP, BOT = spell(SMALL, SOL)
assert TOP == BOT == "abcaaabc"
assert search(SMALL[:3], max_len=30) is None

ALT = ("Top, four dominoes numbered 1 to 4: a over ab, b over ca, ca over a, abc over c. Bottom, the match 1, 2, 3, "
       "1, 4 as two rows of eight letters. The top row is cut into the pieces a, b, ca, a, abc and the bottom row "
       "into ab, ca, a, ab, c, each piece marked with the number of its domino. Both rows read a b c a a a b c, and "
       "dotted lines join the letters at the same place.")

LW = 0.32           # the width of a letter


def domino(c, x, y, top, bot, n):
    w = LW * max(len(top), len(bot)) + 0.2
    c.rounded_rect(x, y - 0.6, x + w, y, 0.06, color="ink", width=0.6, fill=tint("accent", 0.93))
    c.path([(x, y - 0.3), (x + w, y - 0.3)], color="muted", width=0.4)
    c.label((x + w / 2, y - 0.15), top, pos="center", size="footnotesize")
    c.label((x + w / 2, y - 0.45), bot, pos="center", size="footnotesize")
    c.label((x + w / 2, y), str(n), pos="above", size="scriptsize", color="muted")
    return x + w


def pieces(c, x0, y, words, nums, above):
    x = x0
    for w, n in zip(words, nums):
        x1 = x + LW * len(w)
        c.path([(x, y), (x1, y), (x1, y - 0.3), (x, y - 0.3)], closed=True, color="ink", width=0.5,
               fill=tint("accent", 0.93))
        for k, ch in enumerate(w):
            c.label((x + LW * (k + 0.5), y - 0.15), ch, pos="center", size="footnotesize")
        c.label(((x + x1) / 2, y if above else y - 0.3), str(n), pos="above" if above else "below",
                size="scriptsize", color="muted")
        x = x1


@figure("f5-rice-pcp", size=(FULL, 2.0), alt=ALT)
def pcp(c):
    c.view(-0.1, 6.0, -2.3, 0.35)
    x = 0.6
    for n, (t, b) in enumerate(SMALL, 1):
        x = domino(c, x, 0.0, t, b, n) + 0.35
    x0 = (6.0 - LW * len(TOP)) / 2
    nums = [i + 1 for i in SOL]
    pieces(c, x0, -1.1, [SMALL[i][0] for i in SOL], nums, True)
    pieces(c, x0, -1.8, [SMALL[i][1] for i in SOL], nums, False)
    for k in range(len(TOP)):
        xx = x0 + LW * (k + 0.5)
        c.path([(xx, -1.4), (xx, -1.8)], color="accent", width=0.5, dash="dotted")
