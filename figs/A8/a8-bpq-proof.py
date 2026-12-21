"""A8, Chapter 7, fig:bpq-proof. How the results of the chapter lead to Burnside's theorem.

The program lists the results as boxes in three columns and the uses as arrows. It checks that the graph of uses
has no cycle (a topological order exists), that every result has a path to Burnside's theorem except the theorem
that degrees divide the order, which is a side branch, and that each arrow goes between boxes that exist.
"""

from mhb.figlib import FULL, figure, tint

# name: (column, row, text, is math)
BOX = {
    "module": (0, 4.6, "module test", False),
    "ring": (0, 3.4, "sums and products", False),
    "average": (0, 2.2, "averages of roots", False),
    "rational": (0, 1.0, "rational case", False),
    "central": (1, 4.6, r"$\omega_\chi(C)$ integral", False),
    "values": (1, 3.4, r"$\chi(g)$ integral", False),
    "lemma": (1, 2.2, "class lemma", False),
    "power": (1, 1.0, "prime power class", False),
    "burnside": (1, -0.2, r"Burnside's $p^aq^b$", False),
    "degrees": (2, 4.6, r"$\chi(1) \mid |G|$", False),
    "size": (3, 2.2, r"$|C| = [G : C_G(g)]$", False),
    "center": (3, 1.0, r"center of a $p$-group", False),
    "sylow": (3, -0.2, "Sylow subgroups", False),
}
COLS = {0: (0.0, 3.0), 1: (3.8, 6.6), 2: (7.4, 9.4), 3: (10.0, 13.2)}
H = 0.36
USES = [("module", "ring"), ("module", "central"), ("ring", "values"), ("ring", "average"),
        ("rational", "average"), ("average", "lemma"), ("rational", "power"), ("central", "lemma"),
        ("central", "degrees"), ("values", "lemma"), ("lemma", "power"), ("power", "burnside"),
        ("size", "lemma"), ("size", "burnside"), ("center", "burnside"), ("sylow", "burnside")]
assert all(a in BOX and b in BOX for a, b in USES)
order, left = [], dict.fromkeys(BOX)
while left:
    ready = [n for n in left if not any(b == n and a in left for a, b in USES)]
    assert ready, "the graph of uses has a cycle"
    for n in ready:
        order.append(n)
        del left[n]


def reaches(a, b):
    return a == b or any(reaches(y, b) for x, y in USES if x == a)


assert [n for n in BOX if not reaches(n, "burnside")] == ["degrees"]
SERIES = {0: "series1", 1: "series2", 2: "series2", 3: "series3"}

ALT = ("A diagram of rounded boxes joined by arrows. Left column, about algebraic integers: module test, sums and "
       "products, averages of roots, rational case. Middle column, about characters: omega chi of C integral, "
       "chi of g integral, class lemma, prime power class, and Burnside's p to the a q to the b at the bottom in a "
       "bold box. Beside the top of the middle column: chi of 1 divides the order of G. Right column, from A3: the "
       "class size is the index of the centralizer, the center of a p-group, Sylow subgroups. The arrows run from "
       "each result to the results that use it and end at Burnside's theorem.")


def box(n):
    col, y, _, _ = BOX[n]
    x0, x1 = COLS[col]
    return x0, x1, y


@figure("a8-bpq-proof", size=(FULL, 2.6), alt=ALT)
def proof(c):
    heads = {0: "algebraic integers", 1: "characters", 3: "from A3"}
    for col, words in heads.items():
        x0, x1 = COLS[col]
        c.text(((x0 + x1) / 2, 5.35), words, pos="center", size="footnotesize", color="muted")
    for n, (col, y, words, _) in BOX.items():
        x0, x1 = COLS[col]
        bold = n == "burnside"
        c.rounded_rect(x0, y - H, x1, y + H, 0.12, color="ink" if bold else SERIES[col], width=1.2 if bold else 0.6,
                       fill=tint(SERIES[col], 0.88))
        c.text(((x0 + x1) / 2, y), words, pos="center", size="footnotesize")
    kw = dict(color="muted", width=0.6, arrow="->")
    for a, b in USES:
        ax0, ax1, ay = box(a)
        bx0, bx1, by = box(b)
        if (a, b) == ("central", "lemma"):
            c.path([(ax1, ay - 0.15), (ax1 + 0.35, ay - 0.15), (ax1 + 0.35, by + 0.15), (bx1, by + 0.15)], **kw)
        elif BOX[a][0] == BOX[b][0]:
            mid = (ax0 + ax1) / 2
            c.path([(mid, ay - H if ay > by else ay + H), (mid, by + H if ay > by else by - H)], **kw)
        elif BOX[a][0] < BOX[b][0]:
            c.path([(ax1, ay), (bx0, by)], **kw)
        else:
            dy = {("size", "lemma"): -0.15}.get((a, b), 0.0)
            c.path([(ax0, ay + dy), (bx1, by + dy if ay == by else by + 0.1 * (ay - by))], **kw)
