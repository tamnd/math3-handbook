"""F5, Chapter 7, fig:rice-pcp-from-tm. The dominoes of the busy beaver with two states and the word of its match.

The program builds the instance D_{M, w} with f5rice.from_tm, in the order of the Go function FromTM, for BB2 on the
blank tape, and checks that it has 18 dominoes. f5rice.search, with the first domino fixed, finds the shortest
match: 35 dominoes and 50 letters. The word is drawn in two lines of cells, the letters # muted between the blocks,
which are the configurations of the run and then the tape 11H11 losing one letter at a time.
"""

from f5rice import BB2, from_tm, search, spell

from mhb.figlib import FULL, figure, tint

INST = from_tm(BB2, "A", "H")
assert len(INST) == 18
SOL = search(INST, first=0)
assert len(SOL) == 35 and SOL[0] == 0
WORD, BOT = spell(INST, SOL)
assert WORD == BOT and len(WORD) == 50
BLOCKS = WORD.split("#")
assert BLOCKS[1:12] == ["A_", "1B_", "A11", "B_11", "A_111", "1B111", "11H11", "11H1", "11H", "1H", "H"]

ALT = ("Top, 18 dominoes in two rows of nine, each a top word over a bottom word: the first, # over # A blank #, "
       "then 1/1, blank/blank, #/#, #/blank #, then the rows of the machine such as A blank over 1 B and B 1 over "
       "1 H, and the rules for H such as 1 H over H and H # # over #. Bottom, the 50 letters of the match in two "
       "lines of cells: # A blank # 1 B blank # A 1 1 # B blank 1 1 # A blank 1 1 1 # 1 B 1 1 1 # 1 1 H 1 1 # 1 1 "
       "H 1 # 1 1 H # 1 H # H # #. The state letters are shaded.")


def tex(w):
    return "".join({"_": r"{\sqcup}", "#": r"\# "}.get(ch, ch) for ch in w)


def domino(c, x, y, top, bot, w, n):
    c.rounded_rect(x, y - 0.5, x + w, y, 0.05, color="accent" if n == 1 else "ink", width=0.5,
                   fill=tint("accent", 0.85 if n == 1 else 0.94))
    c.path([(x, y - 0.25), (x + w, y - 0.25)], color="muted", width=0.3)
    c.label((x + w / 2, y - 0.125), tex(top), pos="center", size="scriptsize")
    c.label((x + w / 2, y - 0.375), tex(bot), pos="center", size="scriptsize")
    c.label((x + w / 2, y), str(n), pos="above", size="tiny", color="muted", gap=1.0)


CW = 0.3


def cells(c, x0, y, word):
    for k, ch in enumerate(word):
        x = x0 + CW * k
        if ch == "#":
            c.label((x + CW / 2, y - CW / 2), r"\#", pos="center", size="scriptsize", color="muted")
            continue
        fill = tint("accent", 0.7) if ch in "ABH" else "white"
        c.path([(x, y), (x + CW, y), (x + CW, y - CW), (x, y - CW)], closed=True, color="ink", width=0.4,
               fill=fill)
        c.label((x + CW / 2, y - CW / 2), tex(ch), pos="center", size="scriptsize")


@figure("f5-rice-pcp-from-tm", size=(FULL, 2.6), alt=ALT)
def pcp_from_tm(c):
    W, G = 0.85, 0.15
    c.view(-0.1, 9 * (W + G), -2.75, 0.3)
    for n, (t, b) in enumerate(INST):
        r, k = divmod(n, 9)
        domino(c, k * (W + G), -0.8 * r, t, b, W, n + 1)
    cut = WORD.index("#11H11")
    cells(c, 0.0, -1.75, WORD[:cut + 1])
    cells(c, 0.0, -2.3, WORD[cut + 1:])
