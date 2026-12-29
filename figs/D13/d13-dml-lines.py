"""D13, Chapter 4, fig:dml-lines. Left: three lines U, W, Z through the origin of the plane. Right: the five subspaces
{0}, U, W, Z and R^2 as a Hasse diagram, the diamond M_3. Checked: the three directions are pairwise independent, so
the sum of two lines is the plane and their intersection is the origin, and the distributive law fails for U, W, Z."""

from mhb.figlib import figure

DIRS = {"U": (1.0, 0.0), "W": (0.5, 1.0), "Z": (-0.6, 1.0)}


def det(p, q):
    return p[0] * q[1] - p[1] * q[0]


names = list(DIRS)
assert all(abs(det(DIRS[a], DIRS[b])) > 0.3 for a in names for b in names if a < b)

# Subspaces as dimensions with the line, if any: the meet and the join of two different lines.
BOT, TOP = "0", "P"


def join(a, b):
    if a == b or b == BOT:
        return a
    if a == BOT:
        return b
    return TOP


def meet(a, b):
    if a == b or b == TOP:
        return a
    if a == TOP:
        return b
    return BOT


assert meet("U", join("W", "Z")) == "U" and join(meet("U", "W"), meet("U", "Z")) == BOT

AT = {BOT: (4.2, -1.1), "U": (3.2, 0.0), "W": (4.2, 0.0), "Z": (5.2, 0.0), TOP: (4.2, 1.1)}
LAB = {BOT: r"\{\mathbf{0}\}", "U": "U", "W": "W", "Z": "Z", TOP: r"\mathbb{R}^2"}

ALT = ("Left: three lines U, W and Z through the origin of a plane, in three different directions. Right: a Hasse "
       "diagram with five dots. The dot for the origin is at the bottom, the dots for U, W and Z are in the middle "
       "row, and the dot for the whole plane is at the top. Each middle dot is joined to the bottom and to the top.")


@figure("d13-dml-lines", size=(4.4, 2.0), aspect="equal", alt=ALT)
def draw(c):
    for name, (dx, dy) in DIRS.items():
        s = 1.25 / max(abs(dx), abs(dy))
        p, q = (-s * dx, -s * dy), (s * dx, s * dy)
        c.segment(p, q, color="accent", width=1.1)
        c.label(q, name, pos="above right" if dx > 0 else "above left")
    c.point((0, 0), r=2.0)
    c.label((0, 0), r"\mathbf{0}", pos="below right")
    for m in ("U", "W", "Z"):
        c.segment(AT[BOT], AT[m], width=0.6)
        c.segment(AT[m], AT[TOP], width=0.6)
    for x, p in AT.items():
        pos = {BOT: "below", TOP: "above", "U": "left", "W": "right", "Z": "right"}[x]
        c.point(p, label=LAB[x], pos=pos, r=2.2, color="accent" if x in DIRS else "ink", lcolor="ink", halo=True)
