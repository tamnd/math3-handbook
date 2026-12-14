"""F1, Chapter 1, fig:stmt-cards. The four cards of Wason's puzzle: E, K, 4 and 7.

Each card shows one face. The rule to test is "vowel on one side, then even number on the other side". The program
checks which faces are vowels and which are even, so the picture matches the text: E is the only vowel, 4 the only
even number.
"""

from mhb.figlib import figure, tint

FACES = ["E", "K", "4", "7"]
W, H, GAP = 1.0, 1.4, 0.45
assert [f in "AEIOU" for f in FACES] == [True, False, False, False]
assert [f.isdigit() and int(f) % 2 == 0 for f in FACES] == [False, False, True, False]

ALT = "Four playing cards in a row on a table. Their visible faces show the letter E, the letter K, the number 4 and the number 7."


@figure("f1-statements-opening", size=(4.6, 1.45), alt=ALT)
def cards(c):
    for i, face in enumerate(FACES):
        x0 = i * (W + GAP)
        c.rounded_rect(x0 + 0.04, -0.04, x0 + W + 0.04, H - 0.04, 0.12, color=None, fill=tint("muted", 0.7))
        c.rounded_rect(x0, 0, x0 + W, H, 0.12, color="ink", width=0.8, fill="white")
        c.label((x0 + W / 2, H / 2), rf"\mathsf{{{face}}}", pos="center", size="LARGE")
