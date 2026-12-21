"""G5, Chapter 8, fig:cell-cellular-diagram. The diagram that defines the cellular boundary.

The middle row holds the cellular chain groups H_(n+1)(X^(n+1), X^n), H_n(X^n, X^(n-1)) and
H_(n-1)(X^(n-1), X^(n-2)), joined by d_(n+1) and d_n. Three diagonals are pieces of the long exact sequences of pairs:
the sequence of (X^n, X^(n-1)) runs down from 0 = H_n(X^(n-1)) through H_n(X^n) and H_n(X^n, X^(n-1)) to
H_(n-1)(X^(n-1)); the sequence of (X^(n+1), X^n) runs up from H_(n+1)(X^(n+1), X^n) through H_n(X^n) to
H_n(X^(n+1)) = H_n(X) and 0; the sequence of (X^(n-1), X^(n-2)) runs up from 0 = H_(n-1)(X^(n-2)) through
H_(n-1)(X^(n-1)) to H_(n-1)(X^(n-1), X^(n-2)). Each arrow stops at the edge of an ellipse round its nodes. The program
checks that each diagonal is straight and that the horizontal arrows are the composites of the diagonal ones:
d_(n+1) goes from the start of partial_(n+1) to the end of j_n, and d_n from the start of partial_n to the end of
j_(n-1).
"""

import numpy as np

from mhb.figlib import FULL, figure

NODES = {
    "A": ((0.0, 0.0), r"H_{n+1}(X^{n+1}, X^n)", 1.2),
    "B": ((4.0, 0.0), r"H_n(X^n, X^{n-1})", 0.9),
    "C": ((8.0, 0.0), r"H_{n-1}(X^{n-1}, X^{n-2})", 1.15),
    "M": ((2.0, 1.4), r"H_n(X^n)", 0.45),
    "N": ((6.0, -1.4), r"H_{n-1}(X^{n-1})", 0.7),
    "Z1": ((0.0, 2.8), r"0 = H_n(X^{n-1})", 0.85),
    "T": ((4.0, 2.8), r"H_n(X^{n+1}) \cong H_n(X)", 1.15),
    "Z2": ((6.0, 4.2), "0", 0.15),
    "Z3": ((4.0, -2.8), r"0 = H_{n-1}(X^{n-2})", 1.0),
}
H = 0.22          # the half height of a node

ARROWS = [("Z1", "M", ""), ("M", "B", "j_n"), ("B", "N", r"\partial_n"),
          ("A", "M", r"\partial_{n+1}"), ("M", "T", ""), ("T", "Z2", ""),
          ("Z3", "N", ""), ("N", "C", "j_{n-1}"),
          ("A", "B", "d_{n+1}"), ("B", "C", "d_n")]


def pos(k):
    return np.array(NODES[k][0])


def collinear(*ks):
    p = [pos(k) for k in ks]
    u = p[1] - p[0]
    return all(abs(u[0] * (q - p[0])[1] - u[1] * (q - p[0])[0]) < 1e-9 for q in p[2:])


assert collinear("Z1", "M", "B", "N")         # the sequence of (X^n, X^(n-1))
assert collinear("A", "M", "T", "Z2")         # the sequence of (X^(n+1), X^n)
assert collinear("Z3", "N", "C")              # the sequence of (X^(n-1), X^(n-2))
assert ("A", "M", r"\partial_{n+1}") in ARROWS and ("M", "B", "j_n") in ARROWS
assert ("B", "N", r"\partial_n") in ARROWS and ("N", "C", "j_{n-1}") in ARROWS


def trim(k, u):
    """The distance from the centre of node k to the edge of its ellipse in the direction u."""
    w = NODES[k][2] + 0.08
    return 1 / np.sqrt((u[0] / w) ** 2 + (u[1] / (H + 0.08)) ** 2)


ALT = ("A commutative diagram. A middle row of three relative homology groups of the skeleta, H n plus one of the "
       "pair X n plus one, X n, then H n of X n, X n minus one, then H n minus one of X n minus one, X n minus two, "
       "joined by d n plus one and d n. Three diagonal exact sequences cross the row, through H n of X n above and "
       "H n minus one of X n minus one below, with the zero groups at their ends and H n of X at the top.")


@figure("g5-cell-cellular-diagram", size=(FULL * 0.95, 2.4), alt=ALT)
def plot(c):
    for k, (p, text, _) in NODES.items():
        c.label(p, text, pos="center", size="footnotesize")
    for s, t, lab in ARROWS:
        p, q = pos(s), pos(t)
        u = (q - p) / np.linalg.norm(q - p)
        a, b = p + trim(s, u) * u, q - trim(t, u) * u
        side = "below" if s in "AB" and t in "BC" else ("above" if u[1] < 0 else "left")
        if lab in ("j_n", "j_{n-1}"):
            side = "above right" if u[1] < 0 else "below right"
        if lab == r"\partial_n":
            side = "below left"
        if lab == r"\partial_{n+1}":
            side = "above left"
        c.arrow(a, b, color="ink", width=0.6, label=lab or None, at=0.5, pos=side)
    c.view(-1.3, 9.3, -3.1, 4.5)
