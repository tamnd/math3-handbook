"""F6, Chapter 10, fig:mcc-hexagon. The first hexagon of a braiding, and the signs of the sign rule on graded vector spaces.

(a) The two paths from (A ⊗ B) ⊗ C to B ⊗ (C ⊗ A), written A B for A ⊗ B, are equal. The top path moves A past B ⊗ C in
one step, and the bottom path moves A past B and then past C. (b) For homogeneous vectors a, b and c of degrees |a|, |b|
and |c|, the top path multiplies a ⊗ b ⊗ c by (-1)^(|a|(|b| + |c|)) and the bottom path by (-1)^(|a||b|) (-1)^(|a||c|).
The table lists both signs for the eight choices of degrees. The program checks both hexagons and σ ∘ σ = 1 as signed
permutation matrices on all triples of graded spaces of dimension at most 2.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram


def kron(a, b):
    return [[x * y for x in ra for y in rb] for ra in a for rb in b]


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def tensor(u, v):
    return [(p + q) % 2 for p in u for q in v]


def braid(u, v):
    """e_i ⊗ f_k ↦ (-1)^(|e_i||f_k|) f_k ⊗ e_i, as a matrix."""
    m, n = len(u), len(v)
    s = [[0] * (m * n) for _ in range(m * n)]
    for i, k in product(range(m), range(n)):
        s[k * m + i][i * n + k] = -1 if u[i] and v[k] else 1
    return s


spaces = [list(p) for n in (1, 2) for p in product((0, 1), repeat=n)]
for u, v, w in product(spaces, repeat=3):
    nu, nv, nw = len(u), len(v), len(w)
    assert braid(u, tensor(v, w)) == mul(kron(eye(nv), braid(u, w)), kron(braid(u, v), eye(nw)))
    assert braid(tensor(u, v), w) == mul(kron(braid(u, w), eye(nv)), kron(eye(nu), braid(v, w)))
for u, v in product(spaces, repeat=2):
    assert mul(braid(v, u), braid(u, v)) == eye(len(u) * len(v))
rows = []
for p, q, r in product((0, 1), repeat=3):
    top, bottom = (-1) ** (p * (q + r)), (-1) ** (p * q) * (-1) ** (p * r)
    assert top == bottom == braid([p], tensor([q], [r]))[0][0]
    rows.append((p, q, r, top, bottom))
assert braid([1], [1]) == [[-1]] and braid([0, 1], [1]) != eye(2)

ALT = ("Left: a hexagon with (AB)C on the left and B(CA) on the right. The top path goes through A(BC) and (BC)A, with "
       "the arrows alpha, sigma of A and BC, and alpha. The bottom path goes through (BA)C and B(AC), with the arrows "
       "sigma tensor 1, alpha and 1 tensor sigma. Right: a table with the columns |a|, |b|, |c|, top and bottom, and "
       "eight rows. The signs in the last two columns agree in each row, and they are minus exactly when |a| is 1 and "
       "|b| + |c| is odd.")


def sign(s):
    return "+" if s > 0 else "-"


@figure("f6-mcc-hexagon", size=(FULL, 2.0), panels=2, alt=ALT)
def hexagon(a, b):
    d = Diagram(a, size="small", label_size="scriptsize")
    d.obj("S", (0.0, 0.8), "(AB)C")
    d.obj("T1", (1.25, 1.65), "A(BC)")
    d.obj("T2", (2.95, 1.65), "(BC)A")
    d.obj("E", (4.2, 0.8), "B(CA)")
    d.obj("B1", (1.25, 0.0), "(BA)C")
    d.obj("B2", (2.95, 0.0), "B(AC)")
    d.arr("S", "T1", r"\alpha")
    d.arr("T1", "T2", r"\sigma_{A, BC}")
    d.arr("T2", "E", r"\alpha")
    d.arr("S", "B1", r"\sigma_{A, B} \otimes 1", side="right")
    d.arr("B1", "B2", r"\alpha", side="right")
    d.arr("B2", "E", r"1 \otimes \sigma_{A, C}", side="right")
    a.caption = "the first hexagon"
    head = (r"|a|", r"|b|", r"|c|", r"\text{top}", r"\text{bottom}")
    xs = (0.0, 0.5, 1.0, 1.7, 2.6)
    for x, h in zip(xs, head):
        b.label((x, 1.9), h, size="scriptsize", pos="center")
    b.segment((-0.25, 1.72), (2.95, 1.72), color="muted")
    for k, (p, q, r, top, bottom) in enumerate(rows):
        y = 1.52 - 0.22 * k
        col = "accent" if top < 0 else "ink"
        for x, val in zip(xs, (str(p), str(q), str(r), sign(top), sign(bottom))):
            b.label((x, y), val, size="scriptsize", pos="center", color=col)
    b.caption = "the signs of the sign rule"
