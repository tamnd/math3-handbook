"""D13, Chapter 5, fig:brk-stable. The lattice of the stable matchings of the problem of size 4 of Section 5.7, with
proposers A, B, C, D and receivers 1, 2, 3, 4. Checked: of the 24 perfect matchings exactly the six matchings M_1 to
M_6 are stable, the lines are exactly the covers of the order of the proposers, and the coloured matchings M_2, M_3,
M_4, M_6 are exactly the matchings that cover exactly one matching."""

from itertools import permutations

from mhb.figlib import figure

PROP = {"A": "1324", "B": "3124", "C": "4231", "D": "2431"}
RECV = {"1": "DCAB", "2": "ACBD", "3": "CADB", "4": "BCDA"}
P = "ABCD"


def stable(m):
    inv = {r: p for p, r in m.items()}
    for p in P:
        for r in "1234":
            if PROP[p].index(r) < PROP[p].index(m[p]) and RECV[r].index(p) < RECV[r].index(inv[r]):
                return False
    return True


ALL = [dict(zip(P, s)) for s in permutations("1234")]
STABLE = [m for m in ALL if stable(m)]
M = {1: "2431", 2: "3421", 3: "1423", 4: "3241", 5: "1243", 6: "1342"}
M = {i: dict(zip(P, s)) for i, s in M.items()}
assert sorted(map(lambda m: "".join(m[p] for p in P), STABLE)) == sorted("".join(m[p] for p in P) for m in M.values())


def below(a, b):
    return all(PROP[p].index(b[p]) <= PROP[p].index(a[p]) for p in P)


LESS = {(i, j) for i in M for j in M if i != j and below(M[i], M[j])}
COVERS = sorted((i, j) for i, j in LESS if not any((i, k) in LESS and (k, j) in LESS for k in M))
assert COVERS == [(1, 2), (2, 3), (2, 4), (3, 5), (4, 5), (5, 6)]
IRR = sorted(j for j in M if sum(1 for i, k in COVERS if k == j) == 1)
assert IRR == [2, 3, 4, 6]

AT = {1: (0.0, 0.0), 2: (0.0, 0.7), 3: (-0.8, 1.4), 4: (0.8, 1.4), 5: (0.0, 2.1), 6: (0.0, 2.8)}
POS = {1: "right", 2: "right", 3: "left", 4: "right", 5: "right", 6: "right"}


def name(i):
    pairs = r"\,".join(p + M[i][p] for p in P)
    return rf"M_{i}\colon \mathrm{{{pairs}}}"


ALT = ("Six dots in a Hasse diagram: M1 at the bottom, M2 above it, then M3 on the left and M4 on the right, then M5 "
       "above both, and M6 at the top. Each dot carries its matching: M1 is A2 B4 C3 D1, M2 is A3 B4 C2 D1, M3 is "
       "A1 B4 C2 D3, M4 is A3 B2 C4 D1, M5 is A1 B2 C4 D3 and M6 is A1 B3 C4 D2. The dots M2, M3, M4 and M6 are "
       "coloured.")


@figure("d13-brk-stable", size=(4.0, 3.2), aspect="equal", alt=ALT)
def draw(c):
    for i, j in COVERS:
        c.segment(AT[i], AT[j], width=0.6, color="muted")
    for i in M:
        mark = i in IRR
        c.point(AT[i], label=name(i), pos=POS[i], r=2.2 if mark else 1.6, color="accent" if mark else "ink",
                lcolor="ink", size="scriptsize", halo=True)
