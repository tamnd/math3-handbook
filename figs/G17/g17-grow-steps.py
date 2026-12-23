"""G17, Chapter 3, fig:grow-steps.

The proof of the theorem of Gromov as a diagram. The lower row has what is known about G after each step, and the
upper row has the results that enter, with their sections. The arrow back is the induction on the degree d. All
coordinates are in centimetres on the page.
"""

from mhb.figlib import FULL, figure, tint

# the left and right end and the lines of a box
LOWER = [
    (0.0, 2.0, [r"$b_G(n) \leq Cn^d$"]),
    (2.5, 4.8, ["$G$ acts on $V$", r"$0 < \dim V < \infty$"]),
    (5.3, 7.6, [r"$G' \to \mathbb{Z}$ onto", r"$[G : G'] < \infty$"]),
    (8.1, 10.4, [r"$b_K(n) \leq C'n^{d-1}$", "for the kernel $K$"]),
    (10.9, 13.2, ["$G$ is virtually", "nilpotent"]),
]
UPPER = [
    (1.0, 3.6, ["harmonic functions", "3.5, 3.6"]),
    (4.0, 6.2, ["unitary groups", "3.7"]),
    (6.6, 9.1, ["growth of a kernel", "3.8"]),
    (9.5, 11.9, ["solvable groups", "3.4"]),
]
Y0, Y1, HALF = 0.0, 2.1, 0.55
for row in (LOWER, UPPER):
    assert all(p[1] < q[0] for p, q in zip(row, row[1:]))
ALT = ("Two rows of boxes. The lower row says: the growth of G is at most C n to the d; G acts on V with a finite "
       "dimension that is not 0; a subgroup G' of finite index maps onto Z; the kernel K has the degree d - 1; G is "
       "virtually nilpotent. The upper row has harmonic functions, unitary groups, growth of a kernel and solvable "
       "groups, with arrows to the steps between the lower boxes. A dashed arrow goes back from the kernel to the "
       "first box.")


@figure("g17-grow-steps", size=(FULL, 2.2), alt=ALT)
def steps(a):
    a.view(-0.05, 13.25, -1.75, 2.75)
    for row, y in ((LOWER, Y0), (UPPER, Y1)):
        for x0, x1, lines in row:
            low = row is LOWER
            a.rounded_rect(x0, y - HALF, x1, y + HALF, 0.15, color="accent" if low else "muted", width=0.8,
                           fill=tint("accent", 0.9) if low else None)
            for k, line in enumerate(lines):
                a.text(((x0 + x1) / 2, y + (len(lines) - 1 - 2 * k) * 0.21), line, size="footnotesize", gap=0)
    for i, ((_, x0, _), (x1, _, _)) in enumerate(zip(LOWER, LOWER[1:])):
        a.arrow((x0 + 0.05, Y0), (x1 - 0.03, Y0), width=1.1)
        mid = (x0 + x1) / 2
        assert UPPER[i][0] < mid < UPPER[i][1]
        a.arrow((mid, Y1 - HALF - 0.05), (mid, Y0 + 0.14), color="muted", width=0.8)
    x, y = (LOWER[3][0] + LOWER[3][1]) / 2, (LOWER[0][0] + LOWER[0][1]) / 2
    a.path([(x, Y0 - HALF - 0.05), (x, -1.2), (y, -1.2), (y, Y0 - HALF - 0.05)], color="accent", width=1.1,
           dash="dashed", arrow="->")
    a.text(((x + y) / 2, -1.2), "induction: the claim for $d - 1$", pos="below", size="footnotesize", gap=3)
