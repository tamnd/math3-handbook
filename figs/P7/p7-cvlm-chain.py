"""P7, Chapter 12, fig:cvlm-chain. The results that the proofs of the two main theorems of the chapter use.

An arrow from one box to another says that the proof of the second result uses the first. The boxes with a section number
of Chapter 10 are shaded, and the two main theorems have thick frames. The program checks that no two boxes overlap, that
every arrow goes from an earlier section to a later one or stays in one section, and that no arrow runs through a box.
"""

from mhb.figlib import FULL, figure, tint

W, H = 1.5, 0.62
X = [0.75, 3.0, 5.25]
Y = [0.31, 1.41, 2.51]
BOX = {"third": (X[0], Y[2], "10.4", "third lemma of Le Cam"), "lan": (X[0], Y[1], "10.6", "local normality"),
       "convolution": (X[2], Y[2], "12.3", "convolution theorem"), "prekopa": (X[0], Y[0], "12.4", "inequality for integrals"),
       "anderson": (X[1], Y[0], "12.4", "Anderson's lemma"), "shift": (X[2], Y[0], "12.5", "minimax, normal shift"),
       "bayes": (X[1], Y[1], "12.6", "limit of Bayes risks"), "minimax": (X[2], Y[1], "12.6", "minimax theorem")}
MAIN = {"convolution", "minimax"}
MID = (X[0] + X[1]) / 2
G = 0.05
ROUTE = {("third", "convolution"): [(X[0] + W / 2 + G, Y[2] + 0.15), (X[2] - W / 2 - G, Y[2] + 0.15)],
         ("lan", "convolution"): [(X[0] + W / 2 + G, Y[1] + 0.15), (MID, Y[1] + 0.15), (MID, Y[2] - 0.15),
                                  (X[2] - W / 2 - G, Y[2] - 0.15)],
         ("lan", "bayes"): [(X[0] + W / 2 + G, Y[1] - 0.15), (X[1] - W / 2 - G, Y[1] - 0.15)],
         ("bayes", "minimax"): [(X[1] + W / 2 + G, Y[1]), (X[2] - W / 2 - G, Y[1])],
         ("prekopa", "anderson"): [(X[0] + W / 2 + G, Y[0]), (X[1] - W / 2 - G, Y[0])],
         ("anderson", "shift"): [(X[1] + W / 2 + G, Y[0]), (X[2] - W / 2 - G, Y[0])],
         ("shift", "minimax"): [(X[2], Y[0] + H / 2 + G), (X[2], Y[1] - H / 2 - G)]}


def section(name):
    return tuple(int(v) for v in BOX[name][2].split("."))


assert all(section(a) <= section(b) for a, b in ROUTE)
EDGE = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y, _, _) in BOX.items()}
for a in EDGE:
    for b in EDGE:
        p, q = EDGE[a], EDGE[b]
        assert a == b or p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
for pts in ROUTE.values():
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        assert x0 == x1 or y0 == y1
        for p in EDGE.values():
            assert not (min(x0, x1) <= p[2] and p[0] <= max(x0, x1) and min(y0, y1) <= p[3] and p[1] <= max(y0, y1))

ALT = ("Eight boxes in three rows. Top row: 10.4 third lemma of Le Cam, shaded, with an arrow to 12.3 convolution theorem, which has a "
       "thick frame. Middle row: 10.6 local normality, shaded, with one arrow up to 12.3 and one arrow to 12.6 limit of Bayes risks, and "
       "from there an arrow to 12.6 minimax theorem, which has a thick frame. Bottom row: an arrow from 12.4 inequality for integrals to "
       "12.4 Anderson's lemma, from there one to 12.5 minimax for the normal shift, and from there one up to 12.6 minimax theorem.")


@figure("p7-cvlm-chain", size=(FULL, 2.45), alt=ALT)
def chain(c):
    for name, (x, y, number, words) in BOX.items():
        x0, y0, x1, y1 = EDGE[name]
        c.rounded_rect(x0, y0, x1, y1, 0.06, color="accent" if name in MAIN else "ink", width=1.6 if name in MAIN else 0.5,
                       fill=tint("accent", 0.85) if number.startswith("10") else "white")
        c.text((x, y + 0.13), number, size="footnotesize")
        c.text((x, y - 0.13), words, size="footnotesize")
    for pts in ROUTE.values():
        if len(pts) == 2:
            c.arrow(*pts, width=0.7)
        else:
            c.polyline(pts, width=0.7, arrow="->")
