"""D13, Chapter 6, fig:mfl-idempotents. The pentagon N_5 with the names of its elements, and with the coefficients of
e_1 = sum over y of mu(y, 1) y. Checked: the order 0 < a < c < 1, 0 < b < 1 is a lattice with a v b = c v b = 1 and
a ^ b = c ^ b = 0; the values mu(y, 1) come from the recursion and are 1, 0, -1, -1, 1 at 0, a, b, c, 1; their sum is
0; and e_1 is idempotent in the algebra with the product meet."""

from mhb.figlib import FULL, figure

NAMES = ["0", "a", "b", "c", "1"]
LESS = {("0", "a"), ("0", "b"), ("0", "c"), ("0", "1"), ("a", "c"), ("a", "1"), ("b", "1"), ("c", "1")}


def leq(x, y):
    return x == y or (x, y) in LESS


def meet(x, y):
    low = [z for z in NAMES if leq(z, x) and leq(z, y)]
    m = [z for z in low if all(leq(w, z) for w in low)]
    assert len(m) == 1
    return m[0]


def join(x, y):
    up = [z for z in NAMES if leq(x, z) and leq(y, z)]
    m = [z for z in up if all(leq(z, w) for w in up)]
    assert len(m) == 1
    return m[0]


assert join("a", "b") == join("c", "b") == "1" and meet("a", "b") == meet("c", "b") == "0"
MU = {}
for y in ["1", "c", "b", "a", "0"]:
    MU[y] = 1 if y == "1" else -sum(MU[z] for z in NAMES if z != y and leq(y, z) and z in MU)
assert [MU[y] for y in NAMES] == [1, 0, -1, -1, 1] and sum(MU.values()) == 0
square = {}
for x in NAMES:
    for y in NAMES:
        m = meet(x, y)
        square[m] = square.get(m, 0) + MU[x] * MU[y]
assert all(square.get(z, 0) == MU[z] for z in NAMES)

AT = {"0": (0.0, 0.0), "a": (-0.75, 0.75), "c": (-0.75, 1.55), "b": (0.75, 1.15), "1": (0.0, 2.3)}
POS = {"0": "below", "a": "left", "c": "left", "b": "right", "1": "above"}
COVERS = [("0", "a"), ("a", "c"), ("c", "1"), ("0", "b"), ("b", "1")]
assert all(leq(x, y) and not any(z not in (x, y) and leq(x, z) and leq(z, y) for z in NAMES) for x, y in COVERS)
assert len(COVERS) == sum(1 for x in NAMES for y in NAMES if x != y and leq(x, y)
                          and not any(z not in (x, y) and leq(x, z) and leq(z, y) for z in NAMES))
NAME_TEX = {"0": r"\hat{0}", "a": "a", "b": "b", "c": "c", "1": r"\hat{1}"}
SHIFT = 3.2

ALT = ("Two copies of the pentagon. In each, the bottom is joined to a and to b, a is joined to c above it, and c and "
       "b are joined to the top. The left copy names the elements. The right copy gives the coefficients of the "
       "idempotent of the top: 1 at the bottom, 0 at a, minus 1 at b, minus 1 at c and 1 at the top.")


@figure("d13-mfl-idempotents", size=(FULL * 0.7, 1.9), aspect="equal", alt=ALT)
def draw(c):
    for k, shift in enumerate((0.0, SHIFT)):
        for x, y in COVERS:
            p, q = AT[x], AT[y]
            c.segment((p[0] + shift, p[1]), (q[0] + shift, q[1]), width=0.5, color="muted")
        for x, (px, py) in AT.items():
            lab = NAME_TEX[x] if k == 0 else str(MU[x])
            c.point((px + shift, py), label=lab, pos=POS[x], r=1.8, color="accent" if k else "ink", lcolor="ink",
                    size="small", halo=True)
