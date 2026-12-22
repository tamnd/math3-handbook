"""C9, Chapter 1, fig:secd-letters. The letter counts of a text and of two ciphertexts.

The text of 541 letters is the one of examples/C9/games. The program enciphers it with the substitution alphabet
QWERTYUIOPASDFGHJKLZXCVBNM and with a one-time pad on Z/26, whose key letters come from random.Random(1). It counts
the letters and asserts the index of coincidence of each: 0.0644, 0.0644 and 0.0383. The bars are the counts from A
to Z, and the dashed line is the mean 541/26.
"""

import random

from mhb.figlib import figure, style, tint

TEXT = (
    "A merchant in Lisbon wrote to his brother in a secret alphabet of his own. "
    "He was sure that nobody could read his plans, because there are more alphabets "
    "than grains of sand on all the coasts of the world. A rival copied one page while "
    "the messenger was asleep. She did not try any alphabet at all. She counted how "
    "often each sign occurs, and took the most common sign for e. Then she looked for "
    "groups of three signs that came again and again, and found the word the. By noon "
    "she could read half of the lines, and by night she knew which ships would sail, "
    "what they would carry, and how much gold was on board. The merchant had trusted a "
    "very large number, and his rival had never used it."
)
PLAIN = [ord(ch) - 65 for ch in TEXT.upper() if ch.isalpha()]
assert len(PLAIN) == 541
KEY = [ord(ch) - 65 for ch in "QWERTYUIOPASDFGHJKLZXCVBNM"]
assert sorted(KEY) == list(range(26))
RNG = random.Random(1)
SUB = [KEY[x] for x in PLAIN]
PAD = [(x + RNG.randrange(26)) % 26 for x in PLAIN]


def coincidence(s):
    n = [s.count(j) for j in range(26)]
    return sum(k * (k - 1) for k in n) / (len(s) * (len(s) - 1))


assert abs(coincidence(PLAIN) - 0.0644) < 5e-5
assert coincidence(SUB) == coincidence(PLAIN)
assert abs(coincidence(PAD) - 0.0383) < 5e-5
assert sorted(SUB.count(j) for j in range(26)) == sorted(PLAIN.count(j) for j in range(26))
assert SUB.count(19) == max(SUB.count(j) for j in range(26)) == 60

ALT = ("Three bar charts with one bar for each letter from A to Z. In the first, the text, a few bars are high, the "
       "highest at E. In the second, the substitution cipher, the same heights stand in another order, the highest "
       "at T. In the third, the one-time pad, all bars are near a dashed line at the mean.")


@figure("c9-secd-letters", size=(5.3, 2.0), panels=3, aspect="auto", alt=ALT)
def letters(*cs):
    for c, s, words, top in zip(cs, (PLAIN, SUB, PAD), ("text: 0.0644", "substitution: 0.0644", "pad: 0.0383"),
                                (4, 19, None)):
        c.view(-3.5, 27, -9, 72)
        for j in range(26):
            y = s.count(j)
            if y:
                c.polygon([(j + 0.1, 0), (j + 0.9, 0), (j + 0.9, y), (j + 0.1, y)], fill=tint("accent", 0.5),
                          color="accent", width=style.CONSTR)
        c.segment((0, 0), (26, 0), width=style.AXIS)
        c.segment((0, 541 / 26), (26, 541 / 26), color="ink", width=style.CTRL, dash="dashed")
        for y in (20, 40, 60):
            c.segment((-0.7, y), (0, y), width=style.AXIS)
            c.label((0, y), str(y), pos="left", size="footnotesize", gap=3)
        c.segment((0, 0), (0, 64), width=style.AXIS)
        for j in (0, 25) if top is None else (0, top, 25):
            c.text((j + 0.5, 0), chr(65 + j), pos="below", size="footnotesize")
        c.caption = words
