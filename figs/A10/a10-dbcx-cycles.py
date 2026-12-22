"""A10, Chapter 9, fig:dbcx-cycles. Elements whose differential falls by r layers, for r = 2.

The program builds the small complex of the figure and tests the conditions of Z_r^p on it.
"""

from mhb.figlib import FULL, figure

R, P = 2, 0
LAYER = {"z": P - 1, "dz": P, "x": P, "dx": P + 2}       # the layers of the four elements
D = {"z": "dz", "x": "dx"}


def in_z(name, r, p):
    """Is the element in Z_r^p, that is in F^p with its differential in F^(p+r)?"""
    return LAYER[name] >= p and (name not in D or LAYER[D[name]] >= p + r)


assert in_z("x", R, P) and not in_z("x", R + 1, P)
assert in_z("z", R - 1, P - R + 1) and LAYER["dz"] >= P

ALT = ("Three columns for the degrees n minus 1, n and n plus 1, and four horizontal bands for the layers p minus 1 to "
       "p plus 2. An arrow goes from z in the band p minus 1 to dz in the band p. A second arrow goes from x in the "
       "band p to dx in the band p plus 2.")
DX, H = 3.6, 0.85
COL = {"z": 0, "dz": 1, "x": 1, "dx": 2}
SHIFT = {"z": 0.0, "dz": -0.75, "x": 0.75, "dx": 0.0}


def at(name):
    return (COL[name] * DX + SHIFT[name], -(LAYER[name] + 1.5) * H)


@figure("a10-dbcx-cycles", size=(0.9 * FULL, 2.3), alt=ALT)
def cycles(c):
    left, right = -1.5, 2 * DX + 1.5
    for i, t in enumerate(("p - 1", "p", "p + 1", "p + 2")):
        c.region([(left, -i * H), (right, -i * H), (right, -(i + 1) * H), (left, -(i + 1) * H)], color="accent",
                 k=0.06 + 0.09 * i)
        c.label((left - 0.1, -(i + 0.5) * H), t, pos="left", size="small")
    for i in range(5):
        c.segment((left, -i * H), (right, -i * H), color="muted", width=0.5)
    for i, t in enumerate(("C^{n-1}", "C^n", "C^{n+1}")):
        c.label((i * DX, 0.1), t, pos="above")
    for s, t in D.items():
        a, b = at(s), at(t)
        c.arrow((a[0] + 0.15, a[1] - 0.03), (b[0] - 0.15, b[1] + 0.06), color="accent", width=1.0)
    for name in LAYER:
        c.point(at(name), name, pos="above" if name in D else "right", r=1.8)
    c.brace((right + 0.15, -H - 0.04), (right + 0.15, -4 * H), "F^pC", size="small")
