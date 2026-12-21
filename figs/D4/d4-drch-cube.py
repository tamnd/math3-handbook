"""D4, Chapter 6, fig:drch-cube. The cubes Q_3 and Q_4 drawn as bipartite graphs.

The vertices of Q_d are the 0-1 words of length d, adjacent when they differ in one place. The words with an even
number of ones form one part and the words with an odd number of ones form the other. The method: the program puts
the even words on the top row and the odd words on the bottom row, both in increasing order, and draws every edge.
It checks that each edge joins the two rows, that Q_3 has parts of size 4 and 4 and 12 edges, and that Q_4 has
parts of size 8 and 8 and 32 edges, with every vertex of degree d.
"""

from mhb.figlib import FULL, figure, style


def cube(d):
    even = [x for x in range(2 ** d) if bin(x).count("1") % 2 == 0]
    odd = [x for x in range(2 ** d) if bin(x).count("1") % 2 == 1]
    edges = [(x, x ^ (1 << b)) for x in even for b in range(d)]
    return even, odd, edges


E3, O3, ED3 = cube(3)
E4, O4, ED4 = cube(4)
assert (len(E3), len(O3), len(ED3)) == (4, 4, 12) and (len(E4), len(O4), len(ED4)) == (8, 8, 32)
for d, (ev, od, ed) in ((3, (E3, O3, ED3)), (4, (E4, O4, ED4))):
    assert all(x in ev and y in od for x, y in ed)
    assert all(sum(1 for e in ed if v in e) == d for v in ev + od)


def place(ev, od, width):
    pos = {}
    for k, x in enumerate(ev):
        pos[x] = (width * (k + 0.5) / len(ev), 1.0)
    for k, x in enumerate(od):
        pos[x] = (width * (k + 0.5) / len(od), 0.0)
    return pos


P3, P4 = place(E3, O3, 4.0), place(E4, O4, 8.0)
ALT = ("Two bipartite drawings. (a) The cube Q_3: four words with an even number of ones on top, 000, 011, 101 and "
       "110, and four with an odd number below, 001, 010, 100 and 111, with 12 edges; each dot has three edges. "
       "(b) The cube Q_4: eight dots on top and eight below, with 32 edges; each dot has four edges.")


@figure("d4-drch-cube", size=(FULL, 2.0), panels=2, ratios=(1, 2), alt=ALT)
def cubes(a, b):
    for x, y in ED3:
        a.segment(P3[x], P3[y], color="ink", width=style.CURVE)
    for x in E3:
        a.point(P3[x], color="accent", r=2.2)
        a.label(P3[x], format(x, "03b"), pos="above", size="scriptsize")
    for x in O3:
        a.point(P3[x], color="ink", r=2.2)
        a.label(P3[x], format(x, "03b"), pos="below", size="scriptsize")
    a.caption = r"$Q_3$, with $12$ edges"
    for x, y in ED4:
        b.segment(P4[x], P4[y], color="ink", width=style.CTRL)
    for x in E4:
        b.point(P4[x], color="accent", r=2.2)
    for x in O4:
        b.point(P4[x], color="ink", r=2.2)
    b.caption = r"$Q_4$, with $32$ edges"
