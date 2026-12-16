"""A4, Chapter 5, fig:pring-hierarchy. Polynomial rings in the chain of classes of domains.

Left: the nested classes fields, Euclidean domains, PIDs, UFDs and domains of Chapter 4, with Z and F[x] among the
Euclidean domains and Z[x] and F[x, y] among the UFDs that are not PIDs. Right: the steps R -> R[x] -> R[x, y] that
thm:pring-ufd takes, for R = Z and for a field F, with the class of each ring. The program checks the two facts that
put Z[x] and F[x, y] outside the PIDs: no single element generates (2, x) or (x, y), tested on the generators of small
degree whose multiples would have to contain both generators.
"""

from mhb.figlib import FULL, figure

# (2, x) in Z[x]: a generator d divides 2, so d is one of +-1, +-2. It must lie in (2, x), whose elements have an
# even constant term, and it must divide x, so it must divide the coefficient 1. No d does both.
for d in (1, -1, 2, -2):
    assert not (d % 2 == 0 and 1 % d == 0)
# (x, y) in F[x, y]: a generator divides x and y, so it is a nonzero constant, but every element of (x, y) has
# constant term 0. In the monomial model, no exponent pair (i, j) divides both (1, 0) and (0, 1) except (0, 0).
assert [(i, j) for i in range(2) for j in range(2) if i <= 1 and j <= 0 and i <= 0 and j <= 1] == [(0, 0)]

BANDS = [
    ("domains", ""),
    ("UFDs", r"\mathbb{Z}[x], \ F[x, y]"),
    ("PIDs", ""),
    ("Euclidean", r"\mathbb{Z}, \ F[x]"),
    ("fields", r"\mathbb{Q}, \ F"),
]
ROWS = [
    ("R", "R[x]", "R[x, y]", ["UFD", "UFD", "UFD"]),
    (r"\mathbb{Z}", r"\mathbb{Z}[x]", r"\mathbb{Z}[x, y]", ["Euclidean", "UFD", "UFD"]),
    ("F", "F[x]", "F[x, y]", ["field", "Euclidean", "UFD"]),
]

ALT = ("Left: five nested boxes, from outside in: domains; UFDs, with Z[x] and F[x, y]; PIDs; Euclidean domains, "
       "with Z and F[x]; fields, with Q and F. Right: three rows of arrows. The top row is R to R[x] to R[x, y], with "
       "UFD under each. The second is Z to Z[x] to Z[x, y], labelled Euclidean, UFD, UFD. The third is F to F[x] to "
       "F[x, y], labelled field, Euclidean, UFD.")


@figure("a4-pring-hierarchy", size=(FULL, 2.4), panels=2, ratios=(1.1, 1), share=False, alt=ALT)
def hierarchy(left, right):
    for k, (name, ex) in enumerate(BANDS):
        x0, x1, y0, y1 = 0.45 * k, 7 - 0.45 * k, 0.15 * k, 5.2 - 0.9 * k
        left.rounded_rect(x0, y0, x1, y1, 0.25, color="accent" if k == 1 else "ink", width=1.0 if k == 1 else 0.6)
        yt = y1 - 0.42
        left.text((x0 + 0.2, yt), name, pos="right", size="scriptsize")
        if ex:
            left.label((x1 - 0.2, yt), ex, pos="left", size="scriptsize")
    for r, (a, b, cc, kinds) in enumerate(ROWS):
        y = -1.3 * r
        xs = [0, 2.3, 4.8]
        color = "accent" if r == 0 else "ink"
        for x, t, kind in zip(xs, (a, b, cc), kinds):
            right.label((x, y), t, pos="center", size="footnotesize", color=color, gap=0)
            right.text((x, y - 0.45), kind, pos="center", size="scriptsize", color="muted")
        right.arrow((xs[0] + 0.45, y), (xs[1] - 0.55, y), color=color, width=0.6)
        right.arrow((xs[1] + 0.55, y), (xs[2] - 0.75, y), color=color, width=0.6)
