"""F10, Chapter 11, fig:eftp-assembly. Two assemblies and a map with its tracker.

The assembly on the left is N, cut off at 5, where n has the one realizer, the numeral of n. The assembly on the
right is the set {even, odd} where even has the realizer tt and odd has the realizer ff. The map sends n to its
parity. A tracker t sends each realizer of n to a realizer of the image of n. The program models realizers as names,
defines t on numerals, and checks that t works for each element, which is the condition on a tracker.
"""

from mhb.figlib import FULL, figure

N = 6
LEFT = {n: ["\\overline{%d}" % n] for n in range(N)}
RIGHT = {"even": ["\\mathsf{tt}"], "odd": ["\\mathsf{ff}"]}


def f(n):
    return "even" if n % 2 == 0 else "odd"


def t(r):
    n = int(r[len("\\overline{"):-1])
    return "\\mathsf{tt}" if n % 2 == 0 else "\\mathsf{ff}"


for n, rs in LEFT.items():
    assert rs
    for r in rs:
        assert t(r) in RIGHT[f(n)]
assert all(RIGHT[y] for y in RIGHT)

ALT = ("Left: the numbers 0 to 5 in a column, each with its realizer, the numeral of the number, written beside it. "
       "Right: the two elements even and odd, with the realizers tt and ff. Arrows go from each even number to even "
       "and from each odd number to odd. Below, a line says that the tracker t sends the numeral of n to tt when n "
       "is even and to ff when n is odd.")


@figure("f10-eftp-assembly", size=(FULL * 0.75, 2.2), aspect="auto", alt=ALT)
def assembly(c):
    c.view(0.0, 8.0, -1.2, 6.2)
    pos = {n: (1.6, 5.4 - n) for n in range(N)}
    rpos = {"even": (6.0, 4.0), "odd": (6.0, 1.6)}
    for n, p in pos.items():
        c.point(p, color="ink", r=1.8)
        c.label(p, str(n), pos="right", size="footnotesize", gap=4.0)
        c.label(p, LEFT[n][0], pos="left", size="scriptsize", color="accent", gap=5.0)
        q = rpos[f(n)]
        c.arrow((p[0] + 0.55, p[1]), (q[0] - 0.25, q[1]), color="muted", width=0.45)
    for y, q in rpos.items():
        c.point(q, color="ink", r=1.8)
        c.label(q, "\\text{" + y + "}", pos="above", size="footnotesize", gap=4.0)
        c.label(q, RIGHT[y][0], pos="right", size="scriptsize", color="accent", gap=5.0)
    c.label((4.0, -0.75), "t\\,\\overline{n} = \\mathsf{tt} \\text{ for even } n, \\quad t\\,\\overline{n} = "
            "\\mathsf{ff} \\text{ for odd } n", pos="center", size="scriptsize")
