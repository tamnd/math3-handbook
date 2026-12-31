"""A14, Chapter 9, fig:jns-opening. The bottom of the lattice of the varieties of lattices: the trivial variety,
V(2) above it, and V(M3) and V(N5) above V(2), with lines up to the larger varieties. Checked: the distributive law
holds in 2 and fails in M3 and in N5, at their atoms and at the elements a, b, c of N5."""

from itertools import product

from mhb.figlib import figure


def lattice(covers):
    le = {(x, x) for x in covers} | {(y, x) for x in covers for y in covers[x]}
    while True:
        new = le | {(x, z) for (x, y) in le for (y2, z) in le if y == y2}
        if new == le:
            break
        le = new
    xs = list(covers)

    def join(x, y):
        ups = [z for z in xs if (x, z) in le and (y, z) in le]
        return next(z for z in ups if all((z, w) in le for w in ups))

    def meet(x, y):
        downs = [z for z in xs if (z, x) in le and (z, y) in le]
        return next(z for z in downs if all((w, z) in le for w in downs))

    return xs, join, meet


def distributive(covers):
    xs, j, m = lattice(covers)
    return all(m(x, j(y, z)) == j(m(x, y), m(x, z)) for x, y, z in product(xs, repeat=3))


TWO = {"0": [], "1": ["0"]}
M3 = {"0": [], "u": ["0"], "v": ["0"], "w": ["0"], "1": ["u", "v", "w"]}
N5 = {"0": [], "a": ["0"], "b": ["a"], "c": ["0"], "1": ["b", "c"]}
assert distributive(TWO) and not distributive(M3) and not distributive(N5)

ALT = ("A Hasse diagram of four varieties. At the bottom, the trivial variety. Above it, V(2), the distributive "
       "lattices. Above V(2), side by side, V(M3) on the left and V(N5) on the right. Dashed lines go up from both "
       "to the larger varieties of lattices.")


@figure("a14-jns-opening", size=(3.4, 1.9), alt=ALT)
def opening(c):
    at = {"t": (0, 0), "2": (0, 1), "m": (-1, 2), "n": (1, 2)}
    for p, q in (("t", "2"), ("2", "m"), ("2", "n")):
        c.segment(at[p], at[q], width=0.6)
    for k in ("m", "n"):
        x, y = at[k]
        c.segment((x, y), (x - 0.35, y + 0.6), dash="dashed", color="muted", width=0.6)
        c.segment((x, y), (x + 0.35, y + 0.6), dash="dashed", color="muted", width=0.6)
    c.point(at["t"], r=1.8)
    c.text((0.15, 0), "trivial variety", pos="right", size="scriptsize")
    c.point(at["2"], label=r"\mathsf{V}(\mathbf{2})", pos="right", r=1.8, color="series1")
    c.point(at["m"], label=r"\mathsf{V}(M_3)", pos="left", r=1.8, color="series2")
    c.point(at["n"], label=r"\mathsf{V}(N_5)", pos="right", r=1.8, color="series2")
    c.view(-2.2, 2.2, -0.3, 2.7)
