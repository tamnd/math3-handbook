"""D12, front matter, fig:d12-chapter-graph. The five parts of D12, the chapters in each, and the arrows between the parts.

Every part uses Part I, so Part I sits as a band under the other four parts. An arrow between two upper parts says that a
chapter of the second part uses a chapter of the first. The program checks the arrows against the list of chapter
prerequisites below, and checks that every part uses Part I and that the arrows form no cycle.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I  Foundations", ["1 RAM model, amortized analysis", "2 Sorting and selection"]),
    "II": ("Part II  Divide, store, merge", ["3 Divide and conquer", "4 Data structures", "5 Union-find"]),
    "III": ("Part III  Graphs and design", ["6 Graph algorithms", "7 Greedy algorithms", "8 Dynamic programs"]),
    "IV": ("Part IV  Flows, strings", ["9 Network flows", "10 Strings"]),
    "V": ("Part V  Intractability", ["11 P and NP", "12 Cook-Levin"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses (the "Prerequisites" of its index).
USES = {2: [1], 3: [1, 2], 4: [1, 2], 5: [1, 4], 6: [1, 4], 7: [2, 4, 5, 6], 8: [1, 6], 9: [1, 6], 10: [1, 2],
        11: [1, 8], 12: [6, 8, 11]}
ALL = sorted({(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]})
assert {b for a, b in ALL if a == "I"} == {"II", "III", "IV", "V"}   # every part uses Part I
ARROWS = [(a, b) for a, b in ALL if a != "I"]
assert sorted(ARROWS) == sorted([("II", "III"), ("III", "IV"), ("III", "V")])
ORDER = ["I", "II", "III", "IV", "V"]
assert all(ORDER.index(a) < ORDER.index(b) for a, b in ALL)   # no cycle: every arrow goes forward

LINE, TOP = 0.5, 1.07   # the name of a part takes two lines: "Part II" and its title
X = {"II": (0.0, 4.3), "III": (4.73, 9.03), "IV": (9.46, 12.66), "V": (13.1, 16.3)}
Y0 = 1.55
H = TOP + LINE * max(len(PARTS[p][1]) for p in X) + 0.2   # the upper boxes have one height
BOX = {p: (x0, Y0, x1, Y0 + H) for p, (x0, x1) in X.items()}
BOX["I"] = (0.0, 0.0, 16.3, 1.15)

ALT = ("Five rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I is a "
       "wide band along the bottom, under the other four parts. Above it, from left to right, are Part II, Part III, "
       "Part IV and Part V. Arrows go from Part II to Part III and from Part III to Part IV, and a third arrow goes "
       "over Part IV from Part III to Part V.")


def edge(p, side):
    x0, y0, x1, y1 = BOX[p]
    return {"r": (x1, (y0 + y1) / 2), "l": (x0, (y0 + y1) / 2), "t": ((x0 + x1) / 2, y1),
            "b": ((x0 + x1) / 2, y0)}[side]


@figure("d12-front-chapter-graph", size=(FULL, 3.0), alt=ALT)
def chapter_graph(c):
    x0, y0, x1, y1 = BOX["I"]
    c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent", width=0.6, fill=tint("accent", 0.88))
    c.text((x0 + 0.2, y1 - 0.3), PARTS["I"][0], pos="right", color="accent")
    for x, ch in zip([0.2, 7.0], PARTS["I"][1]):
        c.text((x0 + x, y0 + 0.3), ch, pos="right")
    for p in X:
        name, chapters = PARTS[p]
        x0, y0, x1, y1 = BOX[p]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="ink", width=0.6, fill="white")
        part, title = name.split("  ")
        c.text((x0 + 0.2, y1 - 0.3), part, pos="right", color="accent")
        c.text((x0 + 0.2, y1 - 0.75), title, pos="right", color="accent")
        for i, ch in enumerate(chapters):
            c.text((x0 + 0.2, y1 - TOP - LINE * i - 0.15), ch, pos="right")
    gap = 0.08
    for a, b in ARROWS:
        if (a, b) == ("III", "V"):
            # over Part IV: up from Part III, along the space above Part IV, down into Part V
            p, q = edge(a, "t"), edge(b, "t")
            y = BOX["V"][3] + 0.35
            c.polyline([(p[0], p[1] + gap), (p[0], y), (q[0], y)], width=0.6)
            c.arrow((q[0], y), (q[0], q[1] + gap), width=0.6)
            continue
        p, q = edge(a, "r"), edge(b, "l")
        c.arrow((p[0] + gap, p[1]), (q[0] - gap, q[1]), width=0.6)
