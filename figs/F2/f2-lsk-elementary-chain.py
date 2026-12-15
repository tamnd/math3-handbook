"""F2, Chapter 8, fig:lsk-elementary-chain. A chain A < B < C of elementary substructures drawn as nested universes,
with an element a of A and an element b of B outside A.

The example behind the picture is (Q, <) < (Q u {sqrt 2}, <) < (R, <) (ex:lsk-q-in-r, chk:lsk-downward), with a = 0
and b = sqrt 2. The program checks the inclusions of the sample points that it draws.
"""

from mhb.figlib import FULL, figure

BOXES = [("C", (0.05, 0.05, 8.6, 3.3)), ("B", (0.45, 0.35, 6.0, 2.85)), ("A", (0.85, 0.65, 3.4, 2.4))]
PA, PB = (2.1, 1.5), (4.7, 1.5)


def inside(p, r):
    return r[0] < p[0] < r[2] and r[1] < p[1] < r[3]


assert inside(PA, BOXES[2][1]) and inside(PB, BOXES[1][1]) and not inside(PB, BOXES[2][1])

ALT = ("Three nested rounded boxes: C outside, B inside it, A inside B. A point a lies in A, and a point b lies in B "
       "outside A. To the right two notes: phi of a has the same truth value in A, B and C; psi of b has the same truth "
       "value in B and C. The chain A below B below C is written at the top.")

H_IN = 1.45


@figure("f2-lsk-elementary-chain", size=(FULL, H_IN), alt=ALT)
def chain(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    for name, (x0, y0, x1, y1) in BOXES:
        col = "accent" if name == "A" else "muted"
        c.rounded_rect(x0, y0, x1, y1, 0.2, color=col, width=0.5)
        c.label((x1 - 0.15, y1 - 0.12), rf"\mathfrak{{{name}}}", pos="below left", size="small", color=col)
    c.point(PA, label=r"a", pos="below", color="accent")
    c.point(PB, label=r"b", pos="below")
    xr = 8.9
    c.label((xr, H - 0.35), r"\mathfrak{A} \preccurlyeq \mathfrak{B} \preccurlyeq \mathfrak{C}", pos="right",
            size="small", gap=0)
    c.label((xr, 1.85), r"\varphi(a)\text{: same in } \mathfrak{A}, \mathfrak{B}, \mathfrak{C}", pos="right",
            size="footnotesize", gap=0, color="accent")
    c.label((xr, 1.05), r"\psi(b)\text{: same in } \mathfrak{B}, \mathfrak{C}", pos="right", size="footnotesize",
            gap=0)
