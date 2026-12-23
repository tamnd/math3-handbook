"""N16, Chapter 4, fig:wmx-chacon-towers. The towers of heights 1, 4 and 13 of Chacon's map, at one horizontal scale.

Each tower is a list of exact intervals, and cutting and stacking gives the next one. The program asserts the heights,
that the levels are disjoint and fill [0, 1 - 3^(-n-1)), and that the words of the levels are 0, 0010 and
0010001010010 from the bottom.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, tint

LEN = [Fr(2, 3), Fr(2, 9), Fr(2, 27)]
TOWERS, free = [[Fr(0)]], Fr(2, 3)
for w in LEN[1:]:
    old = TOWERS[-1]
    TOWERS.append(old + [a + w for a in old] + [free] + [a + 2 * w for a in old])
    free += w
WORDS = ["".join("0" if a < Fr(2, 3) else "1" for a in t) for t in TOWERS]
assert WORDS == ["0", "0010", "0010001010010"] and [len(t) for t in TOWERS] == [1, 4, 13]
for n, (t, w) in enumerate(zip(TOWERS, LEN)):
    s = sorted(t)
    assert all(a + w == b for a, b in zip(s, s[1:])) and s[0] == 0 and s[-1] + w == 1 - Fr(1, 3 ** (n + 1))
assert TOWERS[1] == [0, Fr(2, 9), Fr(2, 3), Fr(4, 9)]

ALT = ("Three stacks of bars. The first is one long bar with two cuts and a grey spacer above its middle third. The "
       "second has four shorter bars, the third of them grey, again with two cuts and a spacer above the middle. The "
       "third has thirteen short bars, four of them grey.")


@figure("n16-wmx-chacon-towers", size=(FULL * 0.95, 3.0), aspect="auto", alt=ALT)
def towers(c):
    grey, blue = tint("ink", 0.55), tint("accent", 0.6)
    for n, (x0, t, w, word) in enumerate(zip((0.0, 0.93, 1.42), TOWERS, map(float, LEN), WORDS)):
        for i, s in enumerate(word):
            c.polygon([(x0, i), (x0 + w, i), (x0 + w, i + 0.72), (x0, i + 0.72)], fill=blue if s == "0" else grey,
                      color="ink", width=0.6)
        h = len(t)
        if h < 13:
            for j in (1, 2):
                c.segment((x0 + j * w / 3, -0.12), (x0 + j * w / 3, h - 0.14), color="ink", width=0.8, dash="dashed")
            c.polygon([(x0 + w / 3, h), (x0 + 2 * w / 3, h), (x0 + 2 * w / 3, h + 0.72), (x0 + w / 3, h + 0.72)],
                      fill=grey, color="ink", width=0.6, dash="dashed")
            c.text((x0 + 2 * w / 3, h + 0.36), "spacer", pos="right", size="scriptsize", gap=3)
        c.label((x0 + w / 2, -0.15), f"h_{n} = {h}", pos="below", size="footnotesize", gap=4)
    c.label((0, 0.36), r"[0,\tfrac23)", pos="left", size="scriptsize", gap=3)
    for i, name in enumerate((r"[0,\tfrac29)", r"[\tfrac29,\tfrac49)", r"[\tfrac69,\tfrac89)", r"[\tfrac49,\tfrac69)")):
        c.label((0.93, i + 0.36), name, pos="left", size="scriptsize", gap=3)
