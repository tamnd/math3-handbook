"""F8, Chapter 11, fig:mcat-opening. The number of the models of five theories in five infinite sizes.

The program counts the first four rows from the invariants of a model. A cardinal is a finite number or ALEPH + k for
aleph_k, and TOP stands for aleph_omega. A finite cut-off stands for the finite values of an invariant, and a second
cut-off for the infinitely many alephs below aleph_omega: a count that grows with a cut-off means aleph_0 models.
The last row is Cantor's theorem for aleph_0 and, for an uncountable size, the proof of exr:mstr-many-orders with one
block for each ordinal below that size.
"""

from mhb.figlib import FULL, figure, tint

ALEPH, TOP = 10 ** 6, 10 ** 7
SIZES = [ALEPH, ALEPH + 1, ALEPH + 2, ALEPH + 3, TOP]


def row(models, fin, alephs):
    """The entries of a row: the number of the models of each size."""
    inf = [ALEPH + k for k in range(alephs)] + [TOP]
    found = models(range(fin), inf)
    return [sum(1 for size in found if size == s) for s in SIZES]


def show(models):
    """The entries as TeX: a count that depends on a cut-off is aleph_0."""
    a, b, c = row(models, 10, 6), row(models, 20, 6), row(models, 10, 12)
    return [str(x) if x == y == z else r"\aleph_0" for x, y, z in zip(a, b, c)]


sets = show(lambda fin, inf: inf)
spaces = show(lambda fin, inf: [max(ALEPH, d) for d in [*fin, *inf] if d >= 1])
fields = show(lambda fin, inf: [max(ALEPH, d) for d in [*fin, *inf]])
classes = show(lambda fin, inf: [mu for mu in inf for la in inf if la <= mu])
orders = ["1"] + [rf"2^{{{s}}}" for s in (r"\aleph_1", r"\aleph_2", r"\aleph_3", r"\aleph_\omega")]
assert sets == ["1"] * 5
assert spaces == fields == [r"\aleph_0", "1", "1", "1", "1"]
assert classes == ["1", "2", "3", "4", r"\aleph_0"]

ROWS = [("infinite sets", sets), (r"vector spaces over $\mathbb{Q}$", spaces), (r"$\mathrm{ACF}_0$", fields),
        ("two infinite classes", classes), ("dense orders", orders)]
HEAD = [r"\aleph_0", r"\aleph_1", r"\aleph_2", r"\aleph_3", r"\aleph_\omega"]

ALT = ("A table with five rows and the columns aleph_0, aleph_1, aleph_2, aleph_3 and aleph_omega. Infinite sets: "
       "1 in each column. Vector spaces over Q and algebraically closed fields of characteristic 0: aleph_0, then 1 "
       "in each uncountable column. Two infinite classes: 1, 2, 3, 4, aleph_0. Dense orders: 1, then 2 to the size "
       "of the model. The entries 1 in the uncountable columns are colored.")


@figure("f8-mcat-opening", size=(FULL * 0.95, 2.3), alt=ALT)
def opening(c):
    w, h, x0 = 1.7, 0.8, 4.6
    for j, tex in enumerate(HEAD):
        c.label((x0 + (j + 0.5) * w, 0.35), tex, pos="center", size="footnotesize")
    c.text((x0 - 0.2, 0.35), "size of the model", pos="left", size="footnotesize", color="muted")
    c.segment((0, 0), (x0 + 5 * w, 0), color="ink", width=0.8)
    for i, (name, entries) in enumerate(ROWS):
        y = -(i + 0.5) * h
        c.text((x0 - 0.2, y), name, pos="left", size="footnotesize")
        for j, tex in enumerate(entries):
            x = x0 + j * w
            one = j > 0 and tex == "1"
            c.rounded_rect(x + 0.06, y - h / 2 + 0.06, x + w - 0.06, y + h / 2 - 0.06, 0.08, color="muted", width=0.5,
                           fill=tint("accent", 0.82) if one else "white")
            c.label((x + w / 2, y), tex, pos="center", size="footnotesize", color="accent" if one else "ink")
