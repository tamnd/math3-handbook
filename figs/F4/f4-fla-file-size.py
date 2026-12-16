"""F4, Chapter 9, fig:fla-file-size. The length of each part of the Lean file of Chapter 9 next to its text in A1.

Dark bars: the lines of Lean in the listings of Sections 9.2 to 9.7, without blank lines. Light bars: the words of
the section of A1, Chapter 6 that the part formalizes, in hundreds. Section 9.5 formalizes no section of Chapter 6.
The method: the counts were taken from the sources of this commit (lines of the ```lean blocks that are not blank;
words of the A1 files by wc -w); the program checks that the lines add up to the total that the text gives.
"""

from mhb.figlib import FULL, figure, tint

PARTS = ["9.2", "9.3", "9.4", "9.5", "9.6", "9.7"]
A1SEC = ["6.1", "6.2", "6.4", "", "6.3", "6.6"]
LINES = [49, 67, 36, 14, 41, 37]
WORDS = [1877, 1339, 2286, None, 1518, 1451]
assert sum(LINES) == 244
assert 8000 < sum(w for w in WORDS if w) < 9000
BW, GAP = 0.28, 0.85
SY = 0.028                                  # inches per line, and per ten words

ALT = ("A bar chart with six pairs of bars, for Sections 9.2 to 9.7. Dark bars give the lines of Lean: 49, 67, 36, "
       "14, 41 and 37. Light bars give the words of the matching section of A1 in hundreds: about 19, 13, 23, none "
       "for 9.5, 15 and 15. The dark bar of 9.3 is the tallest and five times its light bar.")


@figure("f4-fla-file-size", size=(FULL, 2.6), alt=ALT)
def file_size(c):
    x0 = 0.55
    for v in range(0, 71, 10):
        c.segment((x0 - 0.05, v * SY), (x0 + GAP * 6 + 0.1, v * SY), color="light", width=0.3)
        c.text((x0 - 0.08, v * SY), "$%d$" % v, pos="left", size="tiny", color="muted")
    for k, part in enumerate(PARTS):
        x = x0 + 0.25 + GAP * k
        h = LINES[k] * SY
        c.rounded_rect(x, 0, x + BW, h, 0.01, color="accent", width=0.5, fill="accent")
        c.text((x + BW / 2, h + 0.08), "$%d$" % LINES[k], size="tiny")
        if WORDS[k]:
            hw = WORDS[k] / 100 * SY
            c.rounded_rect(x + BW, 0, x + 2 * BW, hw, 0.01, color="accent", width=0.5, fill=tint("accent", 0.75))
            c.text((x + 1.5 * BW, hw + 0.08), "$%d$" % round(WORDS[k] / 100), size="tiny", color="muted")
        c.text((x + BW, -0.12), part, size="scriptsize")
        c.text((x + BW, -0.27), ("A1, " + A1SEC[k]) if A1SEC[k] else "none", size="tiny", color="muted")
    c.segment((x0, 0), (x0 + GAP * 6 + 0.1, 0), color="ink", width=0.5)
    lx = x0 + 0.3
    c.rounded_rect(lx, 2.05, lx + 0.15, 2.15, 0.01, color="accent", width=0.4, fill="accent")
    c.text((lx + 0.2, 2.1), "lines of Lean", pos="right", size="scriptsize")
    c.rounded_rect(lx + 1.6, 2.05, lx + 1.75, 2.15, 0.01, color="accent", width=0.4, fill=tint("accent", 0.75))
    c.text((lx + 1.8, 2.1), "words of A1, in hundreds", pos="right", size="scriptsize")
