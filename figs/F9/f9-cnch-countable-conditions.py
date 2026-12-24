"""F9, Chapter 6, fig:cnch-countable-conditions. A decreasing sequence of countable conditions and its union."""

from mhb.figlib import FULL, figure, tint

LIMIT = 6.4
ENDS = [LIMIT * (1 - 0.62 ** (n + 1)) for n in range(4)]       # the ends of p_0, ..., p_3
assert all(a < b < LIMIT for a, b in zip(ENDS, ENDS[1:]))
DY, H = 0.56, 0.16

ALT = ("Bars below each other, all with the same left end. The bars p_0, p_1, p_2 and p_3 are longer and longer, and "
       "the new part of each bar is shaded. To the right of p_1, p_2 and p_3 stand the new values f(0) = a_0, "
       "f(1) = a_1 and f(2) = a_2. After dots comes the bar q, longer than all the others, with the words all values "
       "of f. An arrow below the bars is the row of length omega_1.")


def bar(c, x0, x1, y, **kw):
    c.polygon([(x0, y - H), (x1, y - H), (x1, y + H), (x0, y + H)], **kw)


@figure("f9-cnch-countable-conditions", size=(FULL * 0.92, 2.2), alt=ALT)
def countable_conditions(c):
    for n, e in enumerate(ENDS):
        y = -n * DY
        c.label((-0.3, y), rf"p_{n}", pos="left", size="footnotesize")
        if n:
            bar(c, 0, ENDS[n - 1], y, color="muted", width=0.5, fill=tint("muted", 0.85))
            bar(c, ENDS[n - 1], e, y, color="accent", width=0.7, fill=tint("accent", 0.7))
            c.label((e, y), rf"f({n - 1}) = a_{n - 1}", pos="right", size="footnotesize", gap=5)
        else:
            bar(c, 0, e, y, color="muted", width=0.5, fill=tint("muted", 0.85))
    y = -4 * DY
    c.label((-0.52, y), r"\vdots", pos="center", size="footnotesize", color="muted")
    c.label((LIMIT / 2, y), r"\vdots", pos="center", size="footnotesize", color="muted")
    y = -5 * DY
    c.label((-0.3, y), "q", pos="left", size="footnotesize", color="accent")
    bar(c, 0, LIMIT, y, color="accent", width=1.0, fill=tint("accent", 0.7))
    c.text((LIMIT, y), "all values of $f$", pos="right", size="footnotesize", gap=5)
    c.segment((LIMIT, 0.25), (LIMIT, y + H), color="muted", width=0.5, dash="dashed")
    y -= 0.5
    c.arrow((0, y), (8.6, y), color="muted", width=0.7)
    c.label((8.6, y), r"\omega_1", pos="right", size="footnotesize", gap=4)
