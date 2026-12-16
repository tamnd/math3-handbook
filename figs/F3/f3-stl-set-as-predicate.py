"""F3, Chapter 11, fig:stl-set-as-predicate. A subset of N as a function to Prop.

The set of even numbers is the predicate n % 2 = 0. Each of 0..5 has an arrow to True or to False; the members of
the set, whose arrows go to True, are in colour.
"""

from mhb.figlib import FULL, figure

NS = range(6)
MEMBER = {n: n % 2 == 0 for n in NS}
assert [n for n in NS if MEMBER[n]] == [0, 2, 4]

ALT = ("On the left, the numbers 0 to 5 in a column under the label N. On the right, the two propositions True and "
       "False under the label Prop. Arrows go from 0, 2 and 4 to True, in colour, and from 1, 3 and 5 to False. The "
       "caption above says evens : Set N is the function n maps to n % 2 = 0.")


@figure("f3-stl-set-as-predicate", size=(FULL * 0.6, 2.0), alt=ALT)
def set_as_predicate(c):
    y = {n: 2.5 - 0.5 * n for n in NS}
    yt, yf = 1.9, 0.6
    c.label((0, 3.05), r"\mathbb{N}", pos="center", size="footnotesize")
    c.label((3, 3.05), r"\mathtt{Prop}", pos="center", size="footnotesize")
    c.label((3, yt), r"\mathtt{True}", pos="right", size="footnotesize", color="accent")
    c.label((3, yf), r"\mathtt{False}", pos="right", size="footnotesize")
    c.point((3, yt), r=1.8, color="accent")
    c.point((3, yf), r=1.8, color="ink")
    for n in NS:
        col = "accent" if MEMBER[n] else "ink"
        c.point((0, y[n]), r=1.6, color=col)
        c.label((0, y[n]), str(n), pos="left", size="footnotesize", color=col)
        c.arrow((0.1, y[n]), (2.88, yt if MEMBER[n] else yf), color=col, width=0.5)
