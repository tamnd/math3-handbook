"""F8, Chapter 1, fig:mstr-spectra. The four patterns of the numbers of models of size aleph_0 and aleph_1.

The program counts the models from their invariants. A cardinal is a finite number or an index of an aleph. Vector
spaces and algebraically closed fields are given by a dimension, and the fourth example T_P by the pair (u, w). A
finite cut-off stands for the finite values of an invariant: a count that grows with the cut-off means aleph_0 models.
"""

from mhb.figlib import FULL, figure, tint

ALEPH = 10 ** 6                      # aleph_0 is ALEPH, aleph_1 is ALEPH + 1; every number below ALEPH is finite


def total(*parts):
    """The sum of cardinals when at least one of them is infinite."""
    assert max(parts) >= ALEPH
    return max(parts)


def count(cut):
    """For each theory the numbers of models of the sizes aleph_0 and aleph_1, with finite invariants below cut."""
    inv = list(range(cut)) + [ALEPH, ALEPH + 1]
    sets = [d for d in inv if d >= ALEPH]
    fields = [total(ALEPH, d) for d in inv]
    pairs = [total(ALEPH, u, w) for u in inv for w in inv if w >= ALEPH]
    return {name: tuple(sizes.count(ALEPH + k) for k in (0, 1))
            for name, sizes in (("sets", sets), ("fields", fields), ("pairs", pairs))}


small, large = count(10), count(20)
assert small["sets"] == large["sets"] == (1, 1)
assert small["fields"] == (11, 1) and large["fields"] == (21, 1)       # aleph_0 and 1
assert small["pairs"] == (11, 13) and large["pairs"] == (21, 23)       # aleph_0 and aleph_0
# Dense orders: one countable model by Cantor's theorem; 2^aleph_1 models of size aleph_1 by exr:mstr-many-orders.

ALT = ("A table with two columns and two rows. Columns: one or many models of size aleph_0. Rows: one or many models "
       "of size aleph_1. One and one: infinite sets, 1 and 1. Many and one: algebraically closed fields, aleph_0 and "
       "1. One and many: dense orders, 1 and 2 to the aleph_1. Many and many: the theory T_P, aleph_0 and aleph_0.")


@figure("f8-mstr-spectra", size=(FULL * 0.95, 2.3), alt=ALT)
def spectra(c):
    w, h, x0 = 3.6, 1.35, 2.0
    cell = {(0, 0): ("infinite sets", "1", "1"), (1, 0): (r"$\mathrm{ACF}_p$", r"\aleph_0", "1"),
            (0, 1): (r"$\mathrm{DLO}$", "1", r"2^{\aleph_1}"), (1, 1): ("$T_P$", r"\aleph_0", r"\aleph_0")}
    for (i, j), (name, n0, n1) in cell.items():
        x, y = x0 + i * w, -j * h
        c.rounded_rect(x + 0.06, y - h + 0.06, x + w - 0.06, y - 0.06, 0.1, color="ink", width=0.7,
                       fill=tint("accent", 0.94 if (i, j) != (0, 0) else 0.84))
        c.text((x + w / 2, y - 0.42), name, pos="center", size="small")
        c.label((x + w / 2, y - 0.93), rf"{n0} \quad\text{{and}}\quad {n1}", pos="center", size="footnotesize",
                color="accent")
    for i, word in enumerate(("one", "many")):
        c.text((x0 + (i + 0.5) * w, 0.28), rf"{word} of size $\aleph_0$", pos="center", size="footnotesize")
        c.text((x0 - 0.1, -(i + 0.5) * h), rf"{word} of size $\aleph_1$", pos="left", size="footnotesize")
