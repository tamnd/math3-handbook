"""A10, Chapter 13, fig:tdrf-truncation. From the truncations of a complex to page 2.

The program changes the indices of the exact couple as in the proof, and checks that d_1 of the couple becomes the
differential from (a, b) to (a + 2, b - 1).
"""

from mhb.figlib import FULL, figure


def page_two(p, q):
    return 2 * p + q, -p


ARROWS = []
for p in range(-2, 1):
    for q in range(0, 8):
        s, t = page_two(p, q), page_two(p + 1, q)                     # d_1 has the bidegree (1, 0)
        assert t == (s[0] + 2, s[1] - 1) and sum(t) == sum(s) + 1
        if 0 <= s[0] and t[0] <= 3 and t[1] >= 0:
            ARROWS.append((s, t))
assert sorted(ARROWS) == [((0, 1), (2, 0)), ((0, 2), (2, 1)), ((1, 1), (3, 0)), ((1, 2), (3, 1))]

ALT = ("On the left three blocks above each other, with the names H^0(B), H^1(B)[-1] and H^2(B)[-2] from below. "
       "Brackets on their left show that B_0 is the first block, B_{-1} the first two and B_{-2} all three. Colored "
       "curved arrows go from each block to the one below it. An arrow RG leads to a grid of dots with the axes a and "
       "b. Its rows 0, 1 and 2 are at the heights of the blocks, and arrows d_2 go two to the right and one down.")
H, X = 0.95, 7.0


@figure("a10-tdrf-truncation", size=(0.95 * FULL, 1.95), alt=ALT)
def truncation(c):
    names = ("H^0(B)", "H^1(B)[-1]", "H^2(B)[-2]")
    for b, name in enumerate(names):
        y = b * H
        box = [(0, y - 0.36), (2.4, y - 0.36), (2.4, y + 0.36), (0, y + 0.36)]
        c.region(box, color="accent", k=(0.72, 0.82, 0.9)[b], edge="muted", width=0.6)
        c.label((1.2, y), name, pos="center", size="small")
        x = -0.35 - 0.95 * b
        c.path([(x + 0.12, -0.36), (x, -0.36), (x, y + 0.36), (x + 0.12, y + 0.36)], color="muted", width=0.8)
        c.label((x, y + 0.05), f"B_{{{-b}}}", pos="left", size="small")
        if b:
            pts = [(2.5 + 0.42 * (1 - (t / 10 - 1) ** 2), y - 0.08 - (H - 0.16) * t / 20) for t in range(21)]
            c.path(pts, color="accent", width=1.0, arrow="->")
            c.label((2.92, y - H / 2), "[1]", pos="right", size="small", color="accent")
    c.arrow((4.0, H), (5.4, H), label=r"\mathbf{R}G", at=0.5, pos="above", width=1.0)
    c.arrow((X - 0.45, -0.45), (X + 4.0, -0.45), color="muted", width=0.7)
    c.arrow((X - 0.45, -0.45), (X - 0.45, 2 * H + 0.6), color="muted", width=0.7)
    c.label((X + 4.0, -0.45), "a", pos="right", color="muted")
    c.label((X - 0.45, 2 * H + 0.6), "b", pos="left", color="muted")
    for (a, b), (s, t) in ARROWS:
        dx, dy = 1.1 * (s - a), H * (t - b)
        n = (dx * dx + dy * dy) ** 0.5
        u = 0.15 * dx / n, 0.15 * dy / n
        c.arrow((X + 1.1 * a + u[0], H * b + u[1]), (X + 1.1 * s - u[0], H * t - u[1]), color="accent", width=1.0)
    for b in range(3):
        c.region([(X - 0.25, b * H - 0.2), (X + 3.55, b * H - 0.2), (X + 3.55, b * H + 0.2), (X - 0.25, b * H + 0.2)],
                 color="accent", k=(0.72, 0.82, 0.9)[b])
        c.label((X - 0.45, b * H), str(b), pos="left", size="small", color="muted")
        for a in range(4):
            c.point((X + 1.1 * a, b * H), r=1.9)
    for a in range(4):
        c.label((X + 1.1 * a, -0.45), str(a), pos="below", size="small", color="muted")
    c.label((X + 3.75, 1.5 * H), "d_2", pos="right", color="accent")
