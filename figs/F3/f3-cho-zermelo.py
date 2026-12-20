"""F3, Chapter 7, fig:cho-zermelo. The well-order that a choice function builds, point by point.

At step alpha the recursion applies the choice function f to the set of the points not yet listed. The program takes a
set of 7 points and a fixed f that picks the leftmost point of what is left, and lists the points in that order.
"""

from mhb.figlib import FULL, figure, tint

PTS = [(0.3, 0.9), (1.4, 0.3), (0.9, 1.4), (2.2, 1.1), (1.8, 0.6), (2.8, 0.4), (3.2, 1.3)]


def f(rest):
    return min(rest, key=lambda i: (PTS[i][0], PTS[i][1]))


order, rest = [], set(range(len(PTS)))
while rest:
    a = f(rest)
    order.append(a)
    rest.remove(a)
assert sorted(order) == list(range(len(PTS)))

ALT = ("An oval set A with seven points. Each point carries the ordinal of the step that chose it, a_0 to a_6, and "
       "arrows join a_0 to a_1, a_1 to a_2, and so on. Under the oval, the step alpha applies f to A minus the points "
       "chosen before alpha; the recursion stops when no point is left.")


@figure("f3-cho-zermelo", size=(FULL * 0.7, 2.3), alt=ALT)
def zermelo(c):
    c.rounded_rect(-0.2, -0.1, 3.7, 1.8, 0.6, color="ink", width=0.6, fill=tint("accent", 0.93))
    c.label((3.7, 1.8), "A", pos="above right", size="footnotesize")
    for k, i in enumerate(order):
        c.point(PTS[i], r=1.8, color="accent")
        # at a low point both arrows come from above, so the label goes below
        nb = [PTS[order[j]][1] for j in (k - 1, k + 1) if 0 <= j < len(order)]
        low = all(y > PTS[i][1] for y in nb)
        c.label(PTS[i], f"a_{k}", pos="below" if low else "above", size="scriptsize")
        if k:
            c.arrow(PTS[order[k - 1]], PTS[i], width=0.4, color="muted")
    c.label((1.75, -0.15), r"a_\alpha = f(A \setminus \{a_\beta : \beta < \alpha\})", pos="below",
            size="footnotesize")
