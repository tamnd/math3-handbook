"""N16, Chapter 9, fig:orn-code. The text of fig:orn-brackets and its image under Meshalkin's code.

Each bit of the text is an arrow to its place in the image. The program asserts the image of ex:orn-twenty and that each
bit of the text is used at most once.
"""

from mhb.figlib import FULL, figure

D = [0, 2, 1, 0, 0, 3, 3, 3, 1, 2, 2, 2, 2, 0, 2, 0, 2, 0, 1, 1]
STACK, Y, FROM = [], [], {}
for j, a in enumerate(D):
    if a < 2:
        STACK.append(j)
        Y.append("o")
        continue
    if STACK:
        FROM[j] = STACK.pop()
        Y.append(f"{D[FROM[j]] % 2}{a % 2}")
    else:
        Y.append(f"?{a % 2}")
assert " ".join(Y) == "o 00 o o o 01 01 11 o 10 ?0 ?0 ?0 o 00 o 00 o o o"
assert len(set(FROM.values())) == len(FROM) == 7

ALT = ("Two rows of twenty symbols. The upper row has brackets with a bit, the lower row has the letter o or two bits. "
       "Thick lines lead from each open bracket with a partner to the first bit of its partner below. Thin lines lead from each close "
       "bracket down to the second bit. Three first bits are question marks.")


@figure("n16-orn-code", size=(FULL * 0.95, 1.7), aspect="auto", alt=ALT)
def code(c):
    for j, a in enumerate(D):
        c.label((j, 3.0), ("(" if a < 2 else ")") + str(a % 2), pos="center")
        if a >= 2:
            c.segment((j + 0.14, 2.6), (j + 0.2, 0.42), color="muted", width=0.6)
            c.label((j - 0.2, 0.0), Y[j][0], pos="center", color="accent")
            c.label((j + 0.2, 0.0), Y[j][1], pos="center")
        else:
            c.label((j, 0.0), "o", pos="center", color="muted")
    for j, i in FROM.items():
        c.segment((i + 0.14, 2.6), (j - 0.2, 0.42), color="accent", width=1.1)
    c.label((-0.8, 3.0), "x", pos="left")
    c.label((-0.8, 0.0), "y", pos="left")
