"""C9, Chapter 8, fig:dsig-lamport. The grid of Lamport keys for three bits and the boxes that the message 101 opens.

The toy one-way function is f(x) = 4^x mod 2039 on the exponents 0, ..., 1018. The program computes the public values
from the secret values of the text, asserts them, and asserts that the opened values pass the check.
"""

from mhb.figlib import figure, tint

P, G = 2039, 4
SECRET = [(233, 380), (986, 385), (130, 198)]
PUBLIC = [tuple(pow(G, x, P) for x in pair) for pair in SECRET]
assert PUBLIC == [(1788, 858), (1771, 1822), (404, 636)]
MESSAGE = (1, 0, 1)
SIG = [SECRET[i][b] for i, b in enumerate(MESSAGE)]
assert SIG == [380, 986, 198]
assert all(pow(G, s, P) == PUBLIC[i][b] for i, (s, b) in enumerate(zip(SIG, MESSAGE)))

ALT = ("A grid of six boxes in two rows, b = 0 above and b = 1 below, and three columns i = 1, 2, 3. Each box holds "
       "a secret number and, under it, the public value 4 to that power modulo 2039. The boxes of the message 101 are "
       "shaded: row 1 in column 1, row 0 in column 2 and row 1 in column 3, with the secrets 380, 986 and 198.")


@figure("c9-dsig-lamport", size=(4.4, 2.2), aspect="auto", alt=ALT)
def lamport(c):
    c.view(-1.6, 10.2, -0.9, 6.4)
    for i in range(3):
        x0 = 1.0 + 3.0 * i
        c.label((x0 + 1.2, 5.9), f"i = {i + 1}", pos="center", size="footnotesize")
        for b in range(2):
            y0 = 3.0 - 2.9 * b
            opened = MESSAGE[i] == b
            c.rounded_rect(x0, y0, x0 + 2.4, y0 + 2.4, 0.15, color="accent" if opened else "muted",
                           fill=tint("accent", 0.85) if opened else None)
            c.label((x0 + 1.2, y0 + 1.6), f"x = {SECRET[i][b]}", pos="center", size="footnotesize",
                    color="accent" if opened else "ink")
            c.label((x0 + 1.2, y0 + 0.7), f"y = {PUBLIC[i][b]}", pos="center", size="footnotesize")
    for b in range(2):
        c.label((0.2, 4.2 - 2.9 * b), f"b = {b}", pos="left", size="footnotesize")
