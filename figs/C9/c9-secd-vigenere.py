"""C9, Chapter 1, fig:secd-vigenere. The index of coincidence of a Vigenere text against the guessed period.

The text of 541 letters of examples/C9/games is enciphered with the key PRIME. For each guessed period d the program
cuts the ciphertext into d columns and averages their indices of coincidence. It asserts that the average is above
0.066 at d = 5, 10, 15, with 0.0664 at 5, and below 0.048 at every other d up to 15.
"""

from mhb.figlib import figure, style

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
KEY = [ord(ch) - 65 for ch in "PRIME"]
CIPHER = [(x + KEY[i % 5]) % 26 for i, x in enumerate(PLAIN)]


def coincidence(s):
    n = [s.count(j) for j in range(26)]
    return sum(k * (k - 1) for k in n) / (len(s) * (len(s) - 1))


MEAN = {d: sum(coincidence(CIPHER[i::d]) for i in range(d)) / d for d in range(1, 16)}
assert abs(MEAN[1] - 0.0441) < 5e-5 and abs(MEAN[5] - 0.0664) < 5e-5
for d, x in MEAN.items():
    assert x > 0.066 if d % 5 == 0 else x < 0.048

ALT = ("Vertical bars over the guessed period from 1 to 15. The bars at 5, 10 and 15 reach the upper dashed line at "
       "0.0655, the value of English. All the others stay near 0.045, a little above the lower dashed line at 0.0385, "
       "the value of random letters.")


@figure("c9-secd-vigenere", size=(4.6, 2.3), aspect="auto", alt=ALT)
def vigenere(c):
    c.axes(0, 16, 0, 0.08, xlabel="d", ylabel="", xticks=(1, 5, 10, 15), yticks=(0.02, 0.04, 0.06), zero="0",
           over=0.0)
    for y in (0.0655, 1 / 26):
        c.segment((0, y), (16, y), color="muted", width=style.CTRL, dash="dashed")
    c.text((16.1, 0.0655), "English", pos="right", size="footnotesize")
    c.text((16.1, 1 / 26), "random", pos="right", size="footnotesize")
    for d, x in MEAN.items():
        hit = d % 5 == 0
        c.segment((d, 0), (d, x), color="accent" if hit else "ink", width=2.6 if hit else 1.4)
        c.point((d, x), color="accent" if hit else "ink", r=2.0 if hit else 1.5)
