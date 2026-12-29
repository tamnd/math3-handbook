"""A14, Chapter 3, fig:stn-basis. The Stone space S(A) as a box split into the clopen sets hat a and hat a', with a
smaller clopen set hat b inside hat a and a point U of hat a. Checked by eye: the box of hat b lies inside the left
part, and U lies in hat a."""

from mhb.figlib import figure, tint

ALT = ("A rounded box labelled S(A), cut by a vertical line into a left part, hat a, and a right part, hat a prime. "
       "Inside the left part a smaller shaded box is labelled hat b, and a dot labelled U lies in the left part.")


@figure("a14-stn-basis", size=(3.2, 1.8), alt=ALT)
def basis(c):
    c.rounded_rect(0, 0, 4, 2, 0.2, color="ink", width=0.6)
    c.segment((2.2, 0), (2.2, 2), color="ink", width=0.6)
    c.rounded_rect(0.35, 0.3, 1.45, 1.05, 0.1, color="accent", width=0.5, fill=tint("accent", 0.85))
    c.label((0.9, 0.67), r"\widehat{b}", pos="center", size="scriptsize", color="accent")
    c.label((1.1, 1.55), r"\widehat{a}", pos="center", size="scriptsize")
    c.label((3.1, 1.55), r"\widehat{a'}", pos="center", size="scriptsize")
    c.point((1.8, 0.6), "U", pos="right", size="scriptsize")
    c.label((2.0, 2.0), "S(A)", pos="above", size="scriptsize")
