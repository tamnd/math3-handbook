"""A9, Chapter 1, fig:lalg-sl2-table. The bracket table of sl_2.

The left panel puts e, h and f at the corners of a triangle: arrows from h to e and to f carry the factors 2 and -2
of [h, e] = 2e and [h, f] = -2f, and a double arrow from the edge e f to h carries [e, f] = h. The right panel is the
table of [x, y] with x in the row and y in the column. The program computes every entry from the 2 x 2 matrices.
"""

from mhb.figlib import FULL, figure, tint

E = ((0, 1), (0, 0))
H = ((1, 0), (0, -1))
F = ((0, 0), (1, 0))
BASIS = {"e": E, "h": H, "f": F}


def mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def br(a, b):
    p, q = mul(a, b), mul(b, a)
    return tuple(tuple(p[i][j] - q[i][j] for j in range(2)) for i in range(2))


def name(m):
    """Write a matrix of sl_2 as a multiple of e, h or f (the table needs no other kind)."""
    if m == ((0, 0), (0, 0)):
        return "0"
    for n, b in BASIS.items():
        for s in (1, -1, 2, -2):
            if m == tuple(tuple(s * v for v in row) for row in b):
                return {1: "", -1: "-", 2: "2", -2: "-2"}[s] + n
    raise ValueError(m)


ORDER = ["e", "h", "f"]
TABLE = [[name(br(BASIS[x], BASIS[y])) for y in ORDER] for x in ORDER]
assert TABLE == [["0", "-2e", "h"], ["2e", "0", "-2f"], ["-h", "2f", "0"]]

ALT = ("Left: a triangle with h at the top and e and f at the bottom corners. An arrow from h to e is marked times 2, "
       "an arrow from h to f is marked times -2, and an arrow from the bottom edge up to h is marked [e, f] = h. "
       "Right: a three by three table with rows and columns e, h, f; its rows read 0, -2e, h; 2e, 0, -2f; -h, 2f, 0.")


@figure("a9-lalg-sl2-table", size=(FULL, 2.1), panels=2, alt=ALT)
def sl2_table(left, right):
    pe, ph, pf = (0, 0), (1.2, 1.8), (2.4, 0)
    for p, n in ((pe, "e"), (ph, "h"), (pf, "f")):
        left.circle(p, 0.22, color="accent", fill=tint("accent", 0.85))
        left.label(p, n, pos="center")
    left.arrow((1.05, 1.55), (0.15, 0.25), color="accent")
    left.label((0.6, 0.9), r"\times 2", pos="left", color="accent")
    left.arrow((1.35, 1.55), (2.25, 0.25), color="accent")
    left.label((1.8, 0.9), r"\times (-2)", pos="right", color="accent")
    left.segment((0.25, 0), (2.15, 0), color="muted", width=0.6)
    left.arrow((1.2, 0.05), (1.2, 1.5), color="ink", dash="dashed")
    left.label((1.2, 0), "[e, f] = h", pos="below", size="footnotesize")
    s = 0.6
    for k, n in enumerate(ORDER):
        right.label(((k + 1) * s + s / 2, 3.5 * s), n, pos="center")
        right.label((s / 2, (2 - k) * s + s / 2), n, pos="center")
    for i in range(3):
        for j in range(3):
            x, y = (j + 1) * s, (2 - i) * s
            right.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color="muted", width=0.5)
            right.label((x + s / 2, y + s / 2), TABLE[i][j], pos="center", size="footnotesize")
    right.segment((s, 3 * s), (4 * s, 3 * s), color="ink", width=0.8)
    right.segment((s, 0), (s, 3 * s), color="ink", width=0.8)
