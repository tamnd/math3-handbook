"""A10, Chapter 7, fig:lieh-heisenberg. The cochains of the Heisenberg algebra with values in k.

The program computes (df)(x_1, ..., x_{q+1}) for the dual basis by eq:lieh-ce with the trivial module.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

G = "xyz"


def d(S):
    """d of the cochain with the value 1 at the sorted tuple S, as {T: value}."""
    out = {}
    for T in combinations(G, len(S) + 1):
        for i, j in combinations(range(len(T)), 2):
            if (T[i], T[j]) == ("x", "y"):                        # [x, y] = z
                rest = T[:i] + T[i + 1:j] + T[j + 1:]
                if "z" not in rest and tuple(sorted(("z",) + rest)) == S:
                    sign = (-1) ** (i + j) * (-1) ** sum(1 for v in rest if v < "z")
                    out[T] = out.get(T, 0) + sign
    return {T: v for T, v in out.items() if v}


BASIS = {q: list(combinations(G, q)) for q in range(4)}
ARROWS = [(S, T, v) for q in range(4) for S in BASIS[q] for T, v in d(S).items()]
assert ARROWS == [(("z",), ("x", "y"), -1)]
GONE = {S for S, T, _ in ARROWS} | {T for S, T, _ in ARROWS}
BETTI = [sum(1 for S in BASIS[q] if S not in GONE) for q in range(4)]
assert BETTI == [1, 2, 2, 1]

ORDER = {0: [()], 1: [("z",), ("x",), ("y",)], 2: [("x", "y"), ("x", "z"), ("y", "z")], 3: [("x", "y", "z")]}
ALT = ("Four columns of boxes for the cochains of degree 0, 1, 2 and 3. The boxes are 1, then z, x, y with stars, then "
       "the products xy, xz, yz, and then xyz. One arrow with the label minus 1 goes from the box of z to the box of "
       "xy, and these two boxes are white. All other boxes are colored. The dimensions of the cohomology below are "
       "1, 2, 2, 1.")
DX, DY, W, H = 2.9, 0.95, 0.75, 0.32


@figure("a10-lieh-heisenberg", size=(FULL, 2.5), alt=ALT)
def heisenberg(c):
    where = {}
    for q, col in ORDER.items():
        for i, S in enumerate(col):
            y = -(i + (0 if len(col) == 3 else 1)) * DY
            where[S] = (q * DX, y)
            box = [(q * DX - W, y - H), (q * DX + W, y - H), (q * DX + W, y + H), (q * DX - W, y + H)]
            if S not in GONE:
                c.region(box, color="accent", k=0.8)
            c.polygon(box, color="muted", width=0.5)
            c.label((q * DX, y), " ".join(rf"{v}^\ast" for v in S) or "1", pos="center")
        c.label((q * DX, 0.85), rf"C^{q}(\mathfrak{{h}}, k)", pos="center")
        c.label((q * DX, -2 * DY - 0.85), rf"\dim H^{q} = {BETTI[q]}", pos="center", size="small")
    for S, T, v in ARROWS:
        (x0, y0), (x1, y1) = where[S], where[T]
        c.arrow((x0 + W + 0.06, y0), (x1 - W - 0.06, y1), width=1.1)
        c.label(((x0 + x1) / 2, y0), f"{v}", pos="above", size="small")
