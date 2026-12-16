"""F4, Chapter 10, fig:blue-frontier. The frontier of the blueprint of the fundamental theorem of arithmetic.

The graph is examples/F4/blueprint/testdata/fta.txt: 13 nodes of F1, Chapters 7 to 9, with an arc from each node to
each node that uses it. Each node sits in the column of its depth, the number of nodes on the longest path that ends
at it, so the arcs go to the right. The two panels show the plan of the program for two workers (Simulate with
k = 2): after day 2 the proved nodes are those of days 1 and 2, and after day 4 those of days 1 to 4. The program
computes the plan as Simulate does and checks it against the test TestFTA. The dashed line is placed by hand through
the ready nodes, with the proved nodes to its left; the program checks that it is.
"""

from mhb.figlib import FULL, figure, style, tint

# name: (y, words, uses); the column is computed
NODES = {
    "divides": (0.4, "divides", []),
    "wo": (1.6, "well-ordering", []),
    "prime": (0.0, "prime", ["divides"]),
    "gcd": (0.6, "gcd", ["divides"]),
    "rules": (1.2, "rules", ["divides"]),
    "da": (1.8, "division", ["wo"]),
    "ipp": (0.0, "prime product", ["prime", "wo"]),
    "coprime": (0.75, "coprime", ["gcd"]),
    "bezout": (1.5, r"B\'ezout", ["gcd", "rules", "wo", "da"]),
    "dcd": (1.05, "cancel coprime", ["bezout", "coprime"]),
    "euclid": (0.65, "Euclid's lemma", ["dcd", "prime"]),
    "many": (0.65, "Euclid, many", ["euclid"]),
    "fta": (0.3, "FTA", ["many", "ipp"]),
}
COL = {}
for n in NODES:  # the dict lists each node after the nodes that it uses
    COL[n] = 1 + max((COL[u] for u in NODES[n][2]), default=0)
# the order of the nodes in fta.txt, which breaks the ties of Simulate
FILE = ["divides", "rules", "wo", "da", "gcd", "bezout", "coprime", "dcd", "prime", "euclid", "many", "ipp", "fta"]
assert sorted(FILE) == sorted(NODES)


def height(n):
    return 1 + max((height(m) for m in NODES if n in NODES[m][2]), default=0)


def simulate(k):
    """The plan of Simulate in blueprint.go: each day the k ready nodes of the largest height, ties in file order."""
    done, days = set(), []
    while len(done) < len(NODES):
        front = [n for n in FILE if n not in done and all(u in done for u in NODES[n][2])]
        front.sort(key=lambda n: -height(n))
        days.append(front[:k])
        done |= set(front[:k])
    return days


DAYS = simulate(2)
assert len(DAYS) == 8 and len(simulate(1)) == 13 and len(simulate(3)) == 7
assert DAYS[:4] == [["divides", "wo"], ["rules", "da"], ["gcd", "prime"], ["bezout", "coprime"]]
# the frontier lines, as points (x, y) with y going up
LINES = {2: [(2, -0.25), (2, 0.6), (2.5, 0.9), (2.5, 2.0)], 4: [(3, -0.25), (3, 0), (4, 1.05), (4, 2.0)]}
LOOK = {"P": dict(color="series3", fill=tint("series3", 0.55)), "R": dict(color="series1", fill=tint("series1", 0.55)),
        "W": dict(color="muted", fill=tint("muted", 0.8))}


def states(day):
    done = {n for d in DAYS[:day] for n in d}
    return {n: "P" if n in done else "R" if all(u in done for u in NODES[n][2]) else "W" for n in NODES}


def line_at(pts, y):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if y0 <= y <= y1:
            return x0 + (x1 - x0) * (y - y0) / (y1 - y0)


for day, pts in LINES.items():
    st = states(day)
    assert sorted(n for n in st if st[n] == "R") == {2: ["gcd", "prime"], 4: ["dcd", "ipp"]}[day]
    for n, (y, _, _) in NODES.items():
        x, cut = COL[n], line_at(pts, y)
        assert (st[n] == "R" and abs(x - cut) < 1e-9) or (st[n] == "P" and x < cut) or (st[n] == "W" and x > cut), n

ALT = ("Two copies of a graph of 13 nodes in seven columns, from divides and well-ordering at the left to FTA at the "
       "right, with arrows to the right. Top, after day 2: divides, well-ordering, rules and division are teal; gcd "
       "and prime are blue, on a dashed line in the second column; the rest is grey. Bottom, after day 4: also gcd, "
       "prime, Bezout and coprime are teal, and prime product and cancel coprime are blue, on a dashed line in the "
       "third and fourth columns.")


XS = 1.6  # the distance of two columns


@figure("f4-blue-frontier", size=(FULL, 3.6), panels=2, cols=1, share=True, alt=ALT)
def frontier(a, b):
    for c, day in ((a, 2), (b, 4)):
        st = states(day)
        r = 0.09
        for n, (y, _, uses) in NODES.items():
            for u in uses:
                xu, yu = XS * COL[u], NODES[u][0]
                dx, dy = XS * COL[n] - xu, y - yu
                d = (dx * dx + dy * dy) ** 0.5
                c.arrow((xu + r * dx / d, yu + r * dy / d), (XS * COL[n] - r * dx / d, y - r * dy / d),
                        color="muted", width=style.CTRL * 0.8)
        c.path([(XS * x, y) for x, y in LINES[day]], color="series1", width=style.CTRL, dash="dashed")
        for n, (y, words, _) in NODES.items():
            c.circle((XS * COL[n], y), r, width=style.CTRL, **LOOK[st[n]])
            c.text((XS * COL[n], y - 0.1), words, pos="below", size="scriptsize", halo=True)
        c.text((XS * 0.3, 2.0), f"after day {day}", pos="right", size="footnotesize")
