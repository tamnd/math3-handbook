"""D6, Chapter 5, fig:qsym-poset. The poset a < b, a < c with two labellings.

For each labelling theta the program lists the two linear extensions a b c and a c b, reads the labels in that
order, and checks the words 123, 132 with descent sets {} and {2} for theta = (1, 2, 3), and the words 312, 321 with
descent sets {1} and {1, 2} for theta = (3, 1, 2).
"""

from mhb.figlib import FULL, figure

EXTENSIONS = ["abc", "acb"]


def words(theta):
    return ["".join(str(theta[x]) for x in e) for e in EXTENSIONS]


def des(w):
    return [j + 1 for j in range(len(w) - 1) if w[j] > w[j + 1]]


NAT = {"a": 1, "b": 2, "c": 3}
STR = {"a": 3, "b": 1, "c": 2}
assert words(NAT) == ["123", "132"] and [des(w) for w in words(NAT)] == [[], [2]]
assert words(STR) == ["312", "321"] and [des(w) for w in words(STR)] == [[1], [1, 2]]

PLACE = {"a": (0.0, 0.0), "b": (-0.45, 0.6), "c": (0.45, 0.6)}
SIDE = {"a": "below", "b": "left", "c": "right"}
R = 0.13

ALT = ("Two copies of a V-shaped Hasse diagram: a at the bottom, joined by lines to b at the upper left and c at "
       "the upper right. Each element sits in a circle with its label. Left copy: a, b, c have labels 1, 2, 3; below "
       "it the words 123 and 132 with descent sets empty and {2}. Right copy: a, b, c have labels 3, 1, 2; below it "
       "the words 312 and 321 with descent sets {1} and {1,2}.")


def shrink(p, q, r):
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = (dx * dx + dy * dy) ** 0.5
    return (p[0] + r * dx / d, p[1] + r * dy / d), (q[0] - r * dx / d, q[1] - r * dy / d)


@figure("d6-qsym-poset", size=(FULL, 1.9), panels=2, alt=ALT)
def poset(left, right):
    for c, theta in ((left, NAT), (right, STR)):
        for top in "bc":
            p, q = shrink(PLACE["a"], PLACE[top], R)
            c.segment(p, q, width=0.6)
        for x, p in PLACE.items():
            c.circle(p, R, width=0.6)
            c.label(p, str(theta[x]), pos="center", size="small")
            c.label((p[0], p[1]), x, pos=SIDE[x], size="small", gap=17)
        ws = words(theta)
        line = ",\\ ".join(rf"{w}\colon \{{{','.join(map(str, des(w)))}\}}" for w in ws)
        c.label((0, -0.45), line.replace(r"\{\}", r"\varnothing"), pos="center", size="small")
