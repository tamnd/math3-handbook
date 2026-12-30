"""A14, Chapter 5, fig:ogh-commute. Step 1 of the proof of thm:ogh-holder, drawn on a line in an additive model:
f is one unit and f^{m+n} sits at 0. Both ba and ab lie in [f^{m+n}, f^{m+n+2}), so ab < f^{m+n+2} <= ba f^2, and the
gap g from ba to ab is shorter than the gap f^2 from ba to ba f^2. Checked by the asserts with exact fractions."""

from fractions import Fraction as Q

from mhb.figlib import figure

BA, AB, F2 = Q(3, 5), Q(3, 2), Q(2)
BAF2 = BA + F2
assert 0 <= BA < AB < F2 <= BAF2
assert AB - BA < F2

ALT = ("A number line with ticks labelled f to the m plus n, f to the m plus n plus 1 and f to the m plus n plus 2, "
       "one unit apart. In color, the points ba and ab lie between the first and the third tick, and the point ba "
       "times f squared lies beyond the third tick. A brace from ba to ab is labelled g, and a longer brace from ba to "
       "ba times f squared is labelled f squared.")


@figure("a14-ogh-commute", size=(4.4, 1.5), alt=ALT)
def commute(c):
    s = 1.4

    def x(v):
        return float(v) * s

    c.segment((-0.3, 0), (x(BAF2) + 0.3, 0), color="ink", width=0.6)
    for k, t in ((0, "f^{m+n}"), (1, "f^{m+n+1}"), (2, "f^{m+n+2}")):
        c.tick((x(k), 0), (0, 1), length=4)
        c.label((x(k), 0), t, pos="below", size="scriptsize", gap=4)
    for v, t in ((BA, "ba"), (AB, "ab"), (BAF2, "ba f^2")):
        c.point((x(v), 0), r=2.0, color="accent")
        c.label((x(v), 0), t, pos="above", color="accent", size="scriptsize", gap=4)
    c.brace((x(BA), 0.42), (x(AB), 0.42), label="g", size="scriptsize")
    c.brace((x(BA), 0.85), (x(BAF2), 0.85), label="f^2", size="scriptsize")
