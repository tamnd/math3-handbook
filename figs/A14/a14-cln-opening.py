"""A14, Chapter 10, fig:cln-opening. Three nested regions for the ternary operations on {0, 1} that three sets of
operations define: conjunction by itself (7), conjunction and disjunction (18), conjunction and negation (all 256).
Checked: the closure of the three ternary projections under each set of operations has exactly these sizes, and
each sample operation lies in its region and not in the smaller one."""

from itertools import product

from mhb.figlib import figure

PTS = list(product((0, 1), repeat=3))


def table(fn):
    return tuple(fn(*p) for p in PTS)


def close(ops):
    s = {table(lambda *p, i=i: p[i]) for i in range(3)}
    while True:
        new = set(s)
        for ar, op in ops:
            for args in product(s, repeat=ar):
                new.add(tuple(op(*(a[k] for a in args)) for k in range(8)))
        if new == s:
            return s
        s = new


AND = (2, lambda a, b: a & b)
OR = (2, lambda a, b: a | b)
NOT = (1, lambda a: 1 - a)
C1, C2, C3 = close([AND]), close([AND, OR]), close([AND, NOT])
assert (len(C1), len(C2), len(C3)) == (7, 18, 256)
assert C1 < C2 < C3
MEET = table(lambda x, y, z: x & y)
MAJ = table(lambda x, y, z: (x & y) | (x & z) | (y & z))
XOR = table(lambda x, y, z: x ^ y ^ z)
assert MEET in C1 and MAJ in C2 - C1 and XOR in C3 - C2

ALT = ("Three nested rounded boxes. The inner box, conjunction only, holds 7 ternary operations, among them x and y. "
       "The middle box, conjunction and disjunction, holds 18, among them the majority operation. The outer box, "
       "conjunction and negation, holds all 256, among them x plus y plus z modulo 2.")


@figure("a14-cln-opening", size=(4.2, 2.4), alt=ALT)
def opening(c):
    c.rounded_rect(0.0, 0.0, 7.0, 4.0, 0.2, color="muted")
    c.rounded_rect(0.3, 0.3, 5.0, 3.0, 0.2, color="series2")
    c.rounded_rect(0.6, 0.6, 3.0, 2.0, 0.2, color="series1")
    c.text((3.5, 3.55), r"$\wedge$ and $\neg$: all $256$", size="scriptsize")
    c.text((2.65, 2.6), r"$\wedge$ and $\vee$: $18$", size="scriptsize")
    c.text((1.8, 1.6), r"$\wedge$ by itself: $7$", size="scriptsize")
    c.point((1.8, 1.0), label=r"x \wedge y", pos="right", r=1.4)
    c.point((4.0, 1.5), label=r"\operatorname{maj}", pos="above", r=1.4)
    c.point((6.0, 1.8), label=r"x \oplus y \oplus z", pos="above", r=1.4)
