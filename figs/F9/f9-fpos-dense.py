"""F9, Chapter 4, fig:fpos-dense. A dense set and a set that is not dense in the binary tree."""

from itertools import product

from mhb.figlib import FULL, figure

H = 4
NODES = ["".join(s) for n in range(H + 1) for s in product("01", repeat=n)]


def in_d(s):
    return "01" in s


def in_e(s):
    return "1" in s[:2]


assert all(in_d(s + "01") for s in NODES) and not any(in_e("00" + s) for s in NODES)


def pos(s):
    return (sum((1 if b == "1" else -1) * 2.0 ** (-k - 1) for k, b in enumerate(s)) * 4, -0.8 * len(s))


ALT = ("Two copies of the binary tree with four levels below the root, which is at the top. Left: the nodes whose "
       "sequence contains 0 and then 1 are coloured, and so is everything below them. Every node has coloured nodes "
       "below it or can reach one further down. Right: the nodes with a 1 in the first two places are coloured. The node "
       "00 has a ring, and nothing below it is coloured.")


@figure("f9-fpos-dense", size=(FULL * 0.98, 1.9), panels=2, alt=ALT)
def dense(a, b):
    for c, inside in ((a, in_d), (b, in_e)):
        for s in NODES[1:]:
            on = inside(s) and inside(s[:-1])
            c.segment(pos(s[:-1]), pos(s), color="accent" if on else "muted", width=0.9 if on else 0.6)
        for s in NODES:
            c.point(pos(s), r=2.2 if inside(s) else 1.5, color="accent" if inside(s) else "ink")
        for s in ("0", "1", "00", "11"):
            c.label(pos(s), s, pos="left" if s[0] == "0" else "right", size="scriptsize", gap=6)
        for x in (-3, -1, 1, 3):
            c.label((x, -0.8 * H - 0.4), r"\vdots", pos="center", size="scriptsize", color="muted")
    b.circle(pos("00"), 0.2, color="accent", width=0.9)
    a.caption = "dense"
    b.caption = "not dense"
