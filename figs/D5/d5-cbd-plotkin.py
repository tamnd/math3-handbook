"""D5, Chapter 4, fig:cbd-plotkin. The sum of the distances of a code, counted by columns.

The code is {000000, 111100, 110011, 001111}, an (6, 4, 4) binary code. The program checks that all 6 pairs have
distance 4, that each column has two zeros and two ones and so separates 2 * 2 = 4 pairs, that both counts give 24,
and that the Plotkin bound d/(d - n/2) is 4.
"""

from mhb.figlib import figure, tint

WORDS = ["000000", "111100", "110011", "001111"]
PAIRS = [(u, v) for i, u in enumerate(WORDS) for v in WORDS[:i]]
assert all(sum(a != b for a, b in zip(u, v)) == 4 for u, v in PAIRS)
SEP = [sum(u[j] != v[j] for u, v in PAIRS) for j in range(6)]
assert SEP == [4] * 6 and sum(SEP) == 24 == 4 * len(PAIRS) and 4 / (4 - 6 / 2) == 4

ALT = ("An array with 4 rows, the codewords 000000, 111100, 110011 and 001111, and 6 columns. The cells with a 1 are "
       "tinted, two in each column. Under each column stands the number 4, the number of pairs of codewords that differ "
       "there. The sum of the six numbers is 24, which is 6 pairs times the distance 4.")


@figure("d5-cbd-plotkin", size=(4.6, 1.95), alt=ALT)
def plotkin(c):
    for i, w in enumerate(WORDS):
        for j, a in enumerate(w):
            c.polygon([(j, -i), (j + 1, -i), (j + 1, 1 - i), (j, 1 - i)], color="muted", width=0.5,
                      fill=tint("accent", 0.7) if a == "1" else "white")
            c.label((j + 0.5, 0.5 - i), a, pos="center", size="footnotesize", gap=0)
        c.label((-0.15, 0.5 - i), f"c_{i + 1}", pos="left", size="footnotesize")
    for j, s in enumerate(SEP):
        c.label((j + 0.5, -3.65), str(s), pos="center", size="footnotesize", color="accent", gap=0)
    c.text((-0.15, -3.65), "pairs that differ", pos="left", size="footnotesize")
    c.label((6.2, -3.65), r"4 \cdot 6 = 24", pos="right", size="footnotesize", color="accent")
    c.text((6.2, -1.0), "6 pairs of rows", pos="right", size="footnotesize")
    c.label((6.2, -1.75), r"6 \cdot d = 24", pos="right", size="footnotesize")
