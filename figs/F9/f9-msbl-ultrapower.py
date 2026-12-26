"""F9, Chapter 10, fig:msbl-ultrapower. Two functions that are equal on a large set."""

import math

from mhb.figlib import FULL, figure, tint

A, B, END = 1.8, 6.2, 8.0


def f(s):
    return 1.7 + 0.55 * math.sin(0.9 * s)


def g(s):
    if s < A:
        return f(s) + 0.45 * (A - s)
    return f(s) if s <= B else f(s) - 0.5 * (s - B)


S = [END * k / 160 for k in range(161)]
assert all((abs(f(s) - g(s)) < 1e-12) == (A <= s <= B) for s in S if min(abs(s - A), abs(s - B)) > 1e-9)

ALT = ("A horizontal line for the set S with a shaded middle part, which has the name \"large set\". Above it are the "
       "graphs of f and g. Over the middle part they are one thick curve. To the left of it g is above f, and to the "
       "right of it g is below f, as a dashed curve.")


@figure("f9-msbl-ultrapower", size=(FULL * 0.8, 1.9), alt=ALT)
def ultrapower(c):
    c.polygon([(A, 0), (B, 0), (B, 2.7), (A, 2.7)], color=None, width=0, fill=tint("accent", 0.88))
    c.segment((0, 0), (END, 0), color="ink", width=0.9)
    c.segment((A, 0), (B, 0), color="accent", width=2.2)
    c.label((END, 0), "S", pos="right", size="footnotesize", gap=5)
    c.text(((A + B) / 2, 0), "large set", pos="below", size="footnotesize", gap=5)
    c.text((A / 2, 0), "measure 0", pos="below", size="footnotesize", gap=5)
    c.text(((B + END) / 2, 0), "measure 0", pos="below", size="footnotesize", gap=5)
    c.curve([(s, f(s)) for s in S], color="ink", width=1.0)
    c.curve([(s, g(s)) for s in S if s <= A], color="accent", width=1.0, dash="dashed")
    c.curve([(s, g(s)) for s in S if s >= B], color="accent", width=1.0, dash="dashed")
    c.curve([(s, f(s)) for s in S if A <= s <= B], color="ink", width=1.9)
    c.label((0, f(0)), "f", pos="left", size="footnotesize", gap=5)
    c.label((0, g(0)), "g", pos="left", size="footnotesize", color="accent", gap=5)
    c.label((END, f(END)), "f", pos="right", size="footnotesize", gap=5)
    c.label((END, g(END)), "g", pos="right", size="footnotesize", color="accent", gap=5)
    c.label(((A + B) / 2, 2.25), "[f] = [g]", pos="center", size="footnotesize")
