"""D14, Chapter 11, fig:pcpg-composition. The edge e between u and v is replaced by the graph of a tester."""

from mhb.figlib import FULL, figure, tint

CELLS = 8
TESTS = 4
# (test vertex, block, cell): each test vertex reads one bit of the two blocks; nine more places are in the added proof.
READS = [(0, "u", 2), (1, "u", 6), (2, "v", 1), (3, "v", 5)]
assert len(READS) == TESTS and {b for _, b, _ in READS} == {"u", "v"}

ALT = ("Left: a graph with the two vertices u and v as large points. A heavy coloured line with the letter e joins "
       "them, and each has two more grey lines to other vertices that are not drawn. An arrow leads to the right "
       "picture. Right: the vertices are now two rows of eight cells, the block of u with the long word H(a) and the "
       "block of v with the long word H(b). Between them is a coloured box with the label tester for e. In it are "
       "four small squares, the test vertices, and a row of cells below them, the added proof. Coloured lines join "
       "two of the test vertices to cells of the block of u and the other two to cells of the block of v. A line "
       "from each test vertex to the added proof stands for its other nine places. The four cells that are read are "
       "coloured. Grey lines go up from two cells of each block. They belong to the testers of the other edges at u "
       "and v, which are not drawn.")

W = 0.36


@figure("d14-pcpg-composition", size=(FULL, 2.1), alt=ALT)
def draw(c):
    u, v = (0.6, 2.2), (2.7, 2.2)
    for p, ends in ((u, ((0.0, 3.3), (0.0, 1.1))), (v, ((3.3, 3.3), (3.3, 1.1)))):
        for q in ends:
            c.segment(p, q, color="muted", width=1.0)
    c.segment(u, v, color="accent", width=2.2)
    c.label((1.65, 2.3), "e", pos="above", size="small", color="accent")
    c.point(u, r=3.4)
    c.point(v, r=3.4)
    c.label((0.75, 2.12), "u", pos="below", size="small")
    c.label((2.55, 2.12), "v", pos="below", size="small")
    c.arrow((3.6, 2.2), (4.4, 2.2), width=1.0)
    y = 3.0
    start = {"u": 4.9, "v": 10.9}
    c.rounded_rect(7.0, 0.0, 11.7, 2.0, 0.15, color="accent", width=0.9, fill=tint("accent", 0.92))
    c.label((11.8, 0.4), r"\text{tester for } e", pos="right", size="footnotesize")
    tests = [(7.9 + 0.97 * k, 1.5) for k in range(TESTS)]
    for t, b, k in READS:
        c.segment((start[b] + W * (k + 0.5), y), (tests[t][0], tests[t][1] + 0.16), color="accent", width=1.1)
    for x, yy in tests:
        c.segment((x, yy - 0.16), (x, 0.62), color="accent", width=1.1)
        c.polygon([(x - 0.16, yy - 0.16), (x + 0.16, yy - 0.16), (x + 0.16, yy + 0.16), (x - 0.16, yy + 0.16)], width=0.9, fill="white")
    for k in range(12):
        x = 7.19 + W * k
        c.polygon([(x, 0.26), (x + W, 0.26), (x + W, 0.62), (x, 0.62)], width=0.6, fill="white")
    hit = {(b, k) for _, b, k in READS}
    for b, name in (("u", "a"), ("v", "b")):
        for k in range(CELLS):
            x = start[b] + W * k
            c.polygon([(x, y), (x + W, y), (x + W, y + W), (x, y + W)], width=0.7, fill=tint("accent", 0.6) if (b, k) in hit else "white")
        for k, dx in ((1, -0.35), (5, 0.35)):
            x = start[b] + W * (k + 0.5)
            c.segment((x, y + W), (x + dx, y + W + 0.55), color="muted", width=1.0)
        c.label((start[b] + W * CELLS / 2, y + W + 0.85), rf"\text{{block of }} {b}\text{{: }} H({name})", pos="center", size="footnotesize")
    c.view(-0.1, 14.0, -0.1, 4.45)
