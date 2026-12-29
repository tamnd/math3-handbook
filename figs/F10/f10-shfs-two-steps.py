"""F10, Chapter 3, fig:shfs-two-steps. The presheaf P of the five-stage example, with P^+ and P^{++}.

The site is the poset y < d < x1, x2 < c with the topology J_X for X = {y, x1, x2}. P(y) has one element; the other
stages have the two elements 0 and 1, with identities between them. The program builds P, computes P^+ and P^{++} as
the matching families on the least covering sieves, and checks the sizes at y, d, x1, x2, c: (1, 2, 2, 2, 2) for P,
(1, 1, 2, 2, 2) for P^+ and (1, 1, 2, 2, 4) for P^{++}. It also checks that P and P^+ are not sheaves and that P^{++}
is one. Each stage is a box with one dot for each element; the boxes of X are tinted.
"""

from mhb.figlib import FULL, figure

from _shfs import FIVE, FIVE_AT, FIVE_EDGES, FIVE_TEX, FIVE_X, Presheaf, box_exit, five_site, is_sheaf, plus, sizes

SITE = five_site()
assert SITE.least_cover("d") == frozenset({"y"})
assert SITE.least_cover("c") == frozenset({"y", "d", "x1", "x2"})

P = Presheaf({p: [0] if p == "y" else [0, 1] for p in FIVE}, lambda x, p, q: 0 if q == "y" else x)
P1 = plus(SITE, P)
P2 = plus(SITE, P1)
STAGES = ((P, "$P$"), (P1, "$P^{+}$"), (P2, "$P^{++}$"))
SIZES = [sizes(SITE, Q) for Q, _ in STAGES]
assert SIZES == [(1, 2, 2, 2, 2), (1, 1, 2, 2, 2), (1, 1, 2, 2, 4)]
assert [is_sheaf(SITE, Q) for Q, _ in STAGES] == [False, False, True]

ALT = ("Three copies of a five-point poset, drawn as boxes joined by lines: y at the bottom, d above it, x 1 and x 2 "
       "side by side above d, and c at the top. Each box holds one dot for each element of the presheaf there. The "
       "boxes y, x 1 and x 2 are tinted. Left, P: one dot at y and two at each other box. Middle, P plus: one dot at "
       "y and d, two at x 1, x 2 and c. Right, P plus plus: the same, but four dots at c.")

HW, HH, DOT = 0.40, 0.15, 0.19
SIDE = {"y": "left", "d": "left", "x1": "left", "x2": "right", "c": "left"}


def stage_box(c, p, k):
    x, y = FIVE_AT[p]
    if p in FIVE_X:
        c.region([(x - HW, y - HH), (x + HW, y - HH), (x + HW, y + HH), (x - HW, y + HH)], color="accent", k=0.82)
    c.rounded_rect(x - HW, y - HH, x + HW, y + HH, 0.05, color="ink", width=0.5)
    for i in range(k):
        c.point((x + (i - (k - 1) / 2) * DOT, y), color="ink", r=1.5)
    sx = x - HW if SIDE[p] == "left" else x + HW
    c.label((sx, y), FIVE_TEX[p], pos=SIDE[p], size="footnotesize", gap=2.5)


@figure("f10-shfs-two-steps", size=(FULL, 2.2), panels=3, alt=ALT)
def two_steps(*cs):
    for c, (Q, name), sz in zip(cs, STAGES, SIZES):
        c.view(-1.6, 1.6, -0.25, 2.95)
        for a, b in FIVE_EDGES:
            c.segment(box_exit(FIVE_AT[a], FIVE_AT[b], HW, HH, 0.0), box_exit(FIVE_AT[b], FIVE_AT[a], HW, HH, 0.0),
                      color="muted", width=0.5)
        for p, k in zip(FIVE, sz):
            stage_box(c, p, k)
        c.caption = name
