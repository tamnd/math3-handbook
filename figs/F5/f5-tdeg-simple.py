"""F5, Chapter 11, fig:tdeg-simple. A run of Simple for 40 stages on the five programs of PostList.

Row e marks the members of W_e below 16 (runs of 2000 steps), with a bar just right of 2e. The pick of e, if any,
is circled, with its stage. The program runs simple, the mirror of Simple in simple.go, and checks the picks of the
text: 1 at stage 2, 6 at stage 10 and 9 at stage 14, so S = {1, 6, 9}, and the sets W_1 and W_3.
"""

from f5tdeg import POST_LIST, POST_NAMES, in_w, simple

from mhb.figlib import FULL, figure, tint

PICKS = simple(POST_LIST, 40)
assert PICKS == [(0, 1, 2), (2, 6, 10), (4, 9, 14)]
CELLS = range(16)
W = [[x for x in CELLS if in_w(p, x, 2000)] for p in POST_LIST]
assert W[0] == list(CELLS) and W[1] == [] and W[3] == [0, 1, 2, 3]
assert W[2] == [x for x in CELLS if x % 2 == 0] and W[4] == [x for x in CELLS if x % 2 == 1]
assert sorted(x for _, x, _ in PICKS) == [1, 6, 9]

ALT = ("Five rows, e = 0 to 4, over the numbers 0 to 15, with the program name of each row on the left. Dots mark "
       "the members of W_e: all numbers in row 0, none in row 1, the even numbers in row 2, 0 to 3 in row 3 and "
       "the odd numbers in row 4. A bar in row e stands just right of 2e. Circled: 1 in row 0 at stage 2, 6 in "
       "row 2 at stage 10 and 9 in row 4 at stage 14.")

CW, RH = 0.42, 0.42


@figure("f5-tdeg-simple", size=(FULL, 1.9), alt=ALT)
def simple_fig(c):
    c.view(-3.0, 8.6, -2.3, 0.7)
    for x in CELLS:
        c.label(((x + 0.5) * CW, 0.35), str(x), pos="center", size="scriptsize", color="muted")
    for e, name in enumerate(POST_NAMES):
        y = -e * RH
        c.label((-0.1, y), rf"W_{e}\ \mathtt{{{name}}}", pos="left", size="scriptsize")
        for x in W[e]:
            c.point(((x + 0.5) * CW, y), color="ink", r=1.2)
        bx = (2 * e + 1) * CW
        c.segment((bx, y - 0.17), (bx, y + 0.17), color="accent", width=0.9)
    for e, x, s in PICKS:
        y = -e * RH
        c.circle(((x + 0.5) * CW, y), 0.16, color="accent", width=0.7)
        c.label((7.0, y), rf"{x} \text{{ at stage }} {s}", pos="right", size="scriptsize", color="accent")
