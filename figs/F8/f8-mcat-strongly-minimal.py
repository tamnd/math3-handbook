"""F8, Chapter 11, fig:mcat-strongly-minimal. The group (Z/4)^2 over the subgroup of the elements b with 2b = 0.

The program computes the fibers of x -> 2x. It checks that each fiber has four elements, that the fiber over 0 is the
subgroup, and that for x outside the subgroup and each x' in the same fiber some automorphism fixes the subgroup and
maps x to x'.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

G = list(product(range(4), repeat=2))
dbl = lambda x: tuple(2 * t % 4 for t in x)
sub = [x for x in G if dbl(x) == (0, 0)]
assert sorted(sub) == sorted({dbl(x) for x in G}) == [(0, 0), (0, 2), (2, 0), (2, 2)]
fiber = {b: [x for x in G if dbl(x) == b] for b in sub}
assert all(len(f) == 4 for f in fiber.values()) and fiber[(0, 0)] == sub


def maps():
    """All endomorphisms given by a matrix over Z/4, as dictionaries, that are bijections."""
    for a, b, c, d in product(range(4), repeat=4):
        h = {(x, y): ((a * x + c * y) % 4, (b * x + d * y) % 4) for x, y in G}
        if len(set(h.values())) == 16:
            yield h


fixing = [h for h in maps() if all(h[b] == b for b in sub)]
assert len(fixing) == 16
for b in sub[1:]:
    assert all({h[x] for h in fixing} == set(fiber[b]) for x in fiber[b])

ALT = ("Four columns of four elements each, over a colored band with the four elements 00, 02, 20, 22 of the "
       "subgroup. Over 00 stand 00, 02, 20, 22 in color. Over 02 stand 01, 03, 21, 23. Over 20 stand 10, 12, 30, "
       "32. Over 22 stand 11, 13, 31, 33. An arrow points from each column to its element in the band, and the "
       "first arrow has the label 2x. The band has the label 2b = 0, and the columns have the label 2x = b.")


@figure("f8-mcat-strongly-minimal", size=(FULL * 0.9, 2.8), alt=ALT)
def fibers(c):
    dx, dy, y0 = 2.9, 0.75, 1.9
    c.rounded_rect(-1.1, -0.45, 3 * dx + 1.1, 0.45, 0.15, color="accent", width=0.8, fill=tint("accent", 0.85))
    c.text((3 * dx + 1.3, 0), "$2b = 0$", pos="right", size="footnotesize", color="accent")
    name = lambda x: f"{x[0]}{x[1]}"
    for i, b in enumerate(sub):
        x = i * dx
        own = b == (0, 0)
        c.rounded_rect(x - 0.75, y0 - 0.4, x + 0.75, y0 + 3 * dy + 0.4, 0.12, width=0.7,
                       color="accent" if own else "ink", fill=tint("accent", 0.85) if own else "white")
        for k, e in enumerate(fiber[b]):
            c.label((x, y0 + k * dy), name(e), pos="center", size="footnotesize", color="accent" if own else "ink")
        c.arrow((x, y0 - 0.4), (x, 0.45), width=0.8)
        c.label((x, 0), name(b), pos="center", size="footnotesize")
        if i == 0:
            c.label((x, 0.97), "2x", pos="right", size="scriptsize", gap=3, color="muted")
    c.text((3 * dx + 1.3, y0 + 1.5 * dy), "$2x = b$", pos="right", size="footnotesize")
