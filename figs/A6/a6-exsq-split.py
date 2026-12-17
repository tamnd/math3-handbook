"""A6, Chapter 2, fig:exsq-split. A split and a non-split extension of Z/2 by Z/2, as addition tables.

Left: Z/2 + Z/2 in the order (0,0), (1,0), (0,1), (1,1); right: Z/4 in the order 0, 2, 1, 3. In each table the first
two rows and columns are the subgroup K, the image of Z/2, and the cells whose sum lies in K are tinted. The cells
on the diagonal of the lower right block hold x + x for the two elements x over 1. On the left they hold (0,0), so an
element of order 2 lies over 1 and the sequence splits. On the right they hold 2, so no element over 1 has order 2,
and the sequence 0 -> Z/2 -> Z/4 -> Z/2 -> 0 does not split. The program builds both tables and checks these facts.
"""

from mhb.figlib import figure

V4 = [(0, 0), (1, 0), (0, 1), (1, 1)]
Z4 = [0, 2, 1, 3]


def add_v(a, b): return ((a[0] + b[0]) % 2, (a[1] + b[1]) % 2)
def add_z(a, b): return (a + b) % 4


K_V, K_Z = set(V4[:2]), set(Z4[:2])
assert all(add_v(a, b) in K_V for a in V4[:2] for b in V4[:2]) and all(add_z(a, b) in K_Z for a in Z4[:2] for b in Z4[:2])
assert [add_v(x, x) for x in V4[2:]] == [(0, 0), (0, 0)]     # order 2 over 1: a splitting
assert [add_z(x, x) for x in Z4[2:]] == [2, 2]               # no element of order 2 over 1

ALT = ("Two addition tables of four rows and four columns. Left: the group Z/2 plus Z/2, with the elements (0,0), "
       "(1,0), (0,1), (1,1). Right: Z/4, with the elements 0, 2, 1, 3. In both, the cells whose sum lies in the "
       "subgroup of the first two elements are tinted, so the table shows two blocks along each diagonal. The two "
       "diagonal cells of the lower right block are outlined: on the left they hold (0,0), on the right they hold 2.")

S = 0.42


def table(c, elems, add, names, title):
    n = len(elems)
    for j, e in enumerate(elems):
        c.label(((j + 0.5) * S, 0.5 * S), names[j], pos="center", size="scriptsize")
        c.label((-0.5 * S, -(j + 0.5) * S), names[j], pos="center", size="scriptsize")
    k = set(elems[:2])
    for i, a in enumerate(elems):
        for j, b in enumerate(elems):
            s = add(a, b)
            x0, y0 = j * S, -(i + 1) * S
            box = [(x0, y0), (x0 + S, y0), (x0 + S, y0 + S), (x0, y0 + S)]
            if s in k:
                c.region(box, color="accent")
            c.polygon(box, color="muted", width=0.4)
            c.label((x0 + S / 2, y0 + S / 2), names[elems.index(s)], pos="center", size="scriptsize")
            if i >= 2 and i == j:
                c.polygon(box, color="accent", width=1.1)
    c.segment((0, 0), (n * S, 0), color="ink", width=0.6)
    c.segment((0, 0), (0, -n * S), color="ink", width=0.6)
    c.label((n * S / 2, -n * S - 0.25), title, pos="center", size="footnotesize")


@figure("a6-exsq-split", size=(4.6, 2.3), panels=2, alt=ALT)
def split(left, right):
    table(left, V4, add_v, ["00", "10", "01", "11"], r"\mathbb{Z}/2 \oplus \mathbb{Z}/2")
    table(right, Z4, add_z, ["0", "2", "1", "3"], r"\mathbb{Z}/4")
