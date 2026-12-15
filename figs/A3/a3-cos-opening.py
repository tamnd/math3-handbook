"""A3, Chapter 2, fig:cos-opening. The ten subgroups of D_4, each drawn as the symmetries it holds on a small square.

The square has its corners at four places, counterclockwise from the top right, as in Chapter 1. The turn r sends the
place i to i + 1, and s is the reflection in the diagonal through the place 1. The program builds the eight elements
as permutations, finds all subgroups as the closures of a subgroup and one more element, checks that there are ten,
and joins H to K when H is a subgroup of K with no subgroup between them. Each subgroup is drawn as a square with the
axes of its reflections dashed, a small filled square at the centre when it holds the quarter turn r, and a filled
lens when it holds the half turn r^2 but not r (the signs that crystallographers use for these turns).
"""

import math

from mhb.figlib import FULL, figure, tint

N = 4
E = tuple(range(N))
R = tuple((i + 1) % N for i in range(N))
S = tuple((-i) % N for i in range(N))


def mul(p, q):
    return tuple(p[q[i]] for i in range(N))        # first q, then p


def power(p, k):
    out = E
    for _ in range(k):
        out = mul(p, out)
    return out


ROT = [power(R, k) for k in range(N)]
REF = [mul(ROT[k], S) for k in range(N)]
ELEMS = ROT + REF
AXIS = {0: 45, 1: 90, 2: 135, 3: 0}                  # the axis of r^k s, in degrees
for k, a in AXIS.items():                            # r^k s fixes the points of its axis
    t = math.radians(a)
    v = (math.cos(t), math.sin(t))
    place = [(math.cos(math.radians(45 + 90 * i)), math.sin(math.radians(45 + 90 * i))) for i in range(N)]
    for i in range(N):
        j = REF[k][i]                                # the reflection maps the place i to the place j
        d = 2 * (place[i][0] * v[0] + place[i][1] * v[1])
        img = (d * v[0] - place[i][0], d * v[1] - place[i][1])
        assert abs(img[0] - place[j][0]) < 1e-9 and abs(img[1] - place[j][1]) < 1e-9


def closure(gens):
    found = [E]
    for x in found:
        for g in gens:
            y = mul(x, g)
            if y not in found:
                found.append(y)
    return frozenset(found)


SUBS = [frozenset([E])]
for h in SUBS:
    for g in ELEMS:
        if g not in h:
            k = closure(list(h) + [g])
            if k not in SUBS:
                SUBS.append(k)
assert len(SUBS) == 10

NAME = {frozenset([E]): r"\{e\}", closure([R]): r"\langle r\rangle", closure([ROT[2]]): r"\langle r^2\rangle",
        closure(ELEMS): "D_4", closure([S, ROT[2]]): r"\{e, r^2, s, r^2 s\}",
        closure([REF[1], ROT[2]]): r"\{e, r^2, rs, r^3 s\}"}
for k in range(N):
    NAME[closure([REF[k]])] = r"\langle " + ("" if k == 0 else ("r" if k == 1 else f"r^{k}")) + r"s\rangle"
assert set(NAME) == set(SUBS)

# The place of each subgroup: rows by order, the order 2 row as <s>, <r^2 s>, <r^2>, <rs>, <r^3 s>.
ROW2 = [closure([REF[0]]), closure([REF[2]]), closure([ROT[2]]), closure([REF[1]]), closure([REF[3]])]
ROW4 = [closure([S, ROT[2]]), closure([R]), closure([REF[1], ROT[2]])]
POS = {frozenset([E]): (0, 0), closure(ELEMS): (0, 3.9)}
POS.update({h: (-2.8 + 1.4 * i, 1.3) for i, h in enumerate(ROW2)})
POS.update({h: (-1.9 + 1.9 * i, 2.6) for i, h in enumerate(ROW4)})
assert set(POS) == set(SUBS)

H = 0.3


def covers():
    out = []
    for a in SUBS:
        for b in SUBS:
            if a < b and not any(a < m < b for m in SUBS):
                out.append((a, b))
    return out


EDGES = covers()
assert len(EDGES) == 15

ALT = ("A diagram of ten small squares in four rows. At the bottom a plain square for the trivial subgroup. Above it "
       "five squares for the subgroups of order 2: two with a dashed diagonal, one with a lens at the centre for the "
       "half turn, one with a dashed vertical axis and one with a dashed horizontal axis. Above these three squares "
       "for the subgroups of order 4: one with both diagonals and a lens, one with a small filled square at the "
       "centre for the quarter turn, and one with both axes and a lens. At the top the whole group D4, with all four "
       "axes and the quarter turn. Lines join each subgroup to the subgroups just above it that contain it.")


def node(c, h):
    x0, y0 = POS[h]
    c.polygon([(x0 + H, y0 + H), (x0 - H, y0 + H), (x0 - H, y0 - H), (x0 + H, y0 - H)],
              fill=tint("series1", 0.9), color="ink", width=0.7)
    for k in range(N):
        if REF[k] in h:
            t = math.radians(AXIS[k])
            L = H * math.sqrt(2) if AXIS[k] % 90 else H + 0.08
            c.segment((x0 - L * math.cos(t), y0 - L * math.sin(t)), (x0 + L * math.cos(t), y0 + L * math.sin(t)),
                      color="series2", width=0.7, dash="dashed")
    if R in h:
        d = 0.07
        c.polygon([(x0 + d, y0), (x0, y0 + d), (x0 - d, y0), (x0, y0 - d)], fill="series1", color="series1",
                  width=0.4)
    elif ROT[2] in h:
        pts = [(x0 + 0.1 * math.cos(t), y0 + 0.045 * math.sin(t))
               for t in [2 * math.pi * i / 40 for i in range(40)]]
        c.polygon(pts, fill="series1", color="series1", width=0.4)
    c.label((x0 + H + 0.08, y0 - H + 0.02), NAME[h], pos="right", size="scriptsize")


@figure("a3-cos-opening", size=(FULL, 3.4), alt=ALT)
def opening(c):
    for a, b in EDGES:
        (xa, ya), (xb, yb) = POS[a], POS[b]
        c.segment((xa, ya + H), (xb, yb - H), color="muted", width=0.5)
    for h in SUBS:
        node(c, h)
