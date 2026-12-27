"""A15, Chapter 3, fig:schz-hall. The 15 Sylow 2-subgroups of S_3 x D_5 with the Hall subgroups of order 12 and 20."""

from mhb.figlib import WIDE, figure, tint


def dihedral(n):
    return [tuple((s * k + t) % n for k in range(n)) for s in (1, -1) for t in range(n)]


def involutions(n):
    one = tuple(range(n))
    return [g for g in dihedral(n) if g != one and tuple(g[i] for i in g) == one]


T, S = involutions(3), involutions(5)
assert len(T) == 3 and len(S) == 5
ONE3, ONE5 = (0, 1, 2), (0, 1, 2, 3, 4)
SYL = {(i, j): {(a, b) for a in (ONE3, t) for b in (ONE5, s)} for i, t in enumerate(T) for j, s in enumerate(S)}
H12 = [{(a, b) for a in dihedral(3) for b in (ONE5, s)} for s in S]
H20 = [{(a, b) for a in (ONE3, t) for b in dihedral(5)} for t in T]
assert [len(h) for h in H12] == [12] * 5 and [len(h) for h in H20] == [20] * 3
assert all((p <= H12[j]) == (j == b) and (p <= H20[i]) == (i == a) for (a, b), p in SYL.items() for i in range(3) for j in range(5))
ALT = ("Fifteen dots in three rows, marked t1, t2 and t3, and five columns, marked s1 to s5. A tall frame around the second column has the "
       "label S3 times the group of s2, of order 12. A wide frame around the second row has the label of the group of t2 times D5, of "
       "order 20. The frames meet in one filled dot. The other dots are hollow.")


@figure("a15-schz-hall", size=(WIDE, 2.35), alt=ALT)
def hall(c):
    w, h = 1.05, 0.8
    c.rounded_rect(w - 0.38, -0.4, w + 0.38, 2 * h + 0.4, 0.2, color="accent", width=1.5, fill=tint("accent", 0.8))
    c.rounded_rect(-0.45, h - 0.3, 4 * w + 0.45, h + 0.3, 0.2, color="ink", width=1.5)
    for i, j in SYL:
        c.point((j * w, (2 - i) * h), r=3.2, hollow=(i, j) != (1, 1))
    for i in range(3):
        c.label((-0.85, (2 - i) * h), f"t_{i + 1}", pos="center", size="small")
    for j in range(5):
        c.label((j * w, 2 * h + 0.65), f"s_{j + 1}", pos="center", size="small")
    c.label((w, -0.5), r"S_3 \times \langle s_2 \rangle", pos="below", size="small")
    c.label((4 * w + 0.55, h), r"\langle t_2 \rangle \times D_5", pos="right", size="small")
