"""T5, Chapter 12, fig:lhmk-induction. The step from rank n - 1 to rank n, with the places in S and outside of S."""

from mhb.figlib import FULL, figure

ALT = ("At the top a small box h with two variables and a long box -g with n - 2 variables, together the form Q. An arrow "
       "leads from h down to a box c. Beside it is the same long box -g, together the form Q_1. Below is a row of places. "
       "The filled ones form the set S with the note that c is in the class of c_v and g represents c_v. The open ones "
       "are all other places with the note that g has a zero.")


def box(c, x0, x1, y, text, fill):
    pts = [(x0, y), (x1, y), (x1, y + 1), (x0, y + 1)]
    if fill:
        c.region(pts, color="accent", edge="ink", width=0.8)
    else:
        c.polygon(pts, color="ink", width=0.8)
    c.label(((x0 + x1) / 2, y + 0.5), text, pos="center", size="footnotesize", gap=0)


@figure("t5-lhmk-induction", size=(FULL, 2.6), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2.0, 14.0, -3.3, 4.8)
    box(c, 0, 2.6, 3.4, r"h = \langle a_1, a_2 \rangle", True)
    box(c, 2.8, 10.0, 3.4, r"-g = \langle a_3, \dots, a_n \rangle", False)
    box(c, 0.7, 1.9, 1.0, "c", True)
    box(c, 2.8, 10.0, 1.0, r"-g = \langle a_3, \dots, a_n \rangle", False)
    c.arrow((1.3, 3.3), (1.3, 2.12), color="accent")
    c.label((1.55, 2.7), "c = h(y)", pos="right", size="footnotesize", color="accent", gap=0)
    c.label((-0.3, 3.9), "Q", pos="left", size="footnotesize", gap=0)
    c.label((-0.3, 1.5), "Q_1", pos="left", size="footnotesize", gap=0)
    c.text((10.3, 3.9), "rank $n$", pos="right", size="footnotesize", gap=0)
    c.text((10.3, 1.5), "rank $n - 1$", pos="right", size="footnotesize", gap=0)
    for k in range(5):
        c.point((0.4 + 0.9 * k, -0.6), color="accent", r=2.2)
    for k in range(6):
        c.point((7.3 + 0.9 * k, -0.6), color="ink", hollow=True, r=2.2)
    c.label((12.8, -0.6), r"\cdots", pos="center", size="footnotesize", gap=0)
    c.text((2.2, -1.5), r"the places $v \in S$", pos="center", size="footnotesize", gap=0)
    c.text((9.8, -1.5), r"all other places", pos="center", size="footnotesize", gap=0)
    c.text((2.2, -2.5), r"$g$ represents $c_v$, and $c \in c_v\mathbb{Q}_v^{\times 2}$", pos="center", size="footnotesize", gap=0)
    c.text((9.8, -2.5), r"$g$ has a zero, and $c$ is free", pos="center", size="footnotesize", gap=0)
    c.segment((6.0, -3.1), (6.0, -0.2), color="light", width=0.6)
