"""P5, Chapter 5, fig:srcd-rests. The rests of two small codes as a graph.

The arrows come from the rule of the test: from a rest s and a code word c to the rest r with sr = c or cr = s. The
program checks that they are the arrows that the text names.
"""

import math

from mhb.figlib import FULL, figure, tint


def steps(code):
    """The first rests, and all steps (rest, code word, new rest)."""
    first = sorted({w[len(u):] for u in code for w in code if w != u and w.startswith(u)})
    seen, out = list(first), []
    for s in seen:
        for c in code:
            for x, y in ((c, s), (s, c)):
                if x != y and x.startswith(y):
                    r = x[len(y):]
                    out.append((s, c, r))
                    if r not in seen:
                        seen.append(r)
    return first, sorted(set(out))


assert steps(["0", "01", "11"]) == (["1"], [("1", "11", "1")])
assert steps(["0", "01", "10"]) == (["1"], [("0", "01", "1"), ("1", "10", "0")])

R = 0.42


def state(c, p, name, double=False):
    c.circle(p, R, color="ink", width=0.9, fill=tint("accent", 0.85))
    if double:
        c.circle(p, R - 0.08, color="ink", width=0.9)
    c.label(p, name, pos="center")


def start(c, p):
    c.path([(p[0] - 1.5, p[1]), (p[0] - R - 0.05, p[1])], color="muted", width=0.8, arrow="->")
    c.text((p[0] - 1.5, p[1]), "first rest", pos="left", size="footnotesize")


def arc(c, p, q, bend, words):
    d = q[0] - p[0]
    pts = [(p[0] + d * i / 40, p[1] + 4 * bend * (i / 40) * (1 - i / 40)) for i in range(41)]
    keep = [z for z in pts if math.dist(z, p) >= R + 0.05 and math.dist(z, q) >= R + 0.05]
    c.path(keep, color="ink", width=0.8, arrow="->")
    c.label(pts[20], words, pos="above" if bend > 0 else "below", size="footnotesize")


ALT = ("Two panels with circles and arrows. Left: one circle with the rest 1. An arrow from the words first rest points "
       "to it, and a loop at the circle has the code word 11. Right: the circles 1 and 0, and an arrow from the words "
       "first rest to the circle 1. An arrow with the code word 10 goes from 1 to 0, and an arrow with the code word 01 "
       "goes back from 0 to 1. The circle 0 has a double border.")


@figure("p5-srcd-rests", size=(FULL, 1.35), panels=2, alt=ALT)
def rests(a, b):
    p = (0.0, 0.0)
    m, r = (p[0] + R + 0.25, 0.0), 0.4
    loop = [(m[0] - r * math.cos(math.radians(t)), r * math.sin(math.radians(t))) for t in range(0, 361, 6)]
    start(a, p)
    a.path([z for z in loop if math.dist(z, p) >= R + 0.05], color="ink", width=0.8, arrow="->")
    a.label((m[0] + r, 0.0), "11", pos="right", size="footnotesize")
    state(a, p, "1")
    q = (2.4, 0.0)
    start(b, p)
    arc(b, p, q, 0.32, "10")
    arc(b, q, p, -0.32, "01")
    state(b, p, "1")
    state(b, q, "0", double=True)
    a.caption, b.caption = r"the code $\{0, 01, 11\}$", r"the code $\{0, 01, 10\}$"
